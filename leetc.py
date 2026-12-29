import json
import random
import re
import time
from pathlib import Path
from typing import Any, Literal, NotRequired, TypedDict

import click
import httpx

GRAPHQL_URL = "https://leetcode.com/graphql"
TIMEOUT = httpx.Timeout(20.0, connect=10.0)


def make_graphql_request(
    query: str,
    variables: dict,
    client: httpx.Client | None = None,
    max_retries: int = 3,
) -> dict:
    """Send a GraphQL request to LeetCode with retries and custom timeout."""
    last_err: Exception | None = None
    for attempt in range(max_retries):
        try:
            if client is not None:
                response = client.post(GRAPHQL_URL, json={"query": query, "variables": variables})
            else:
                with httpx.Client(timeout=TIMEOUT) as default_client:
                    response = default_client.post(GRAPHQL_URL, json={"query": query, "variables": variables})
            response.raise_for_status()
            return response.json()
        except (httpx.TimeoutException, httpx.TransportError, httpx.HTTPStatusError) as e:
            last_err = e
            if attempt < max_retries - 1:
                time.sleep(1.0 * (attempt + 1))
    if last_err:
        raise last_err
    raise RuntimeError("Failed to execute GraphQL request")


def get_question_details(title_slug: str, client: httpx.Client | None = None) -> dict:
    """Get question details from LeetCode GraphQL API."""
    query = """
    query questionDetail($titleSlug: String!) {
        question(titleSlug: $titleSlug) {
            questionId
            questionFrontendId
            title
            titleSlug
            isPaidOnly
            difficulty
            topicTags {
                name
                slug
            }
        }
    }
    """
    variables = {"titleSlug": title_slug}
    data = make_graphql_request(query, variables, client=client)
    return data["data"]["question"]


def get_urls() -> tuple[dict[str, set[str]], set[str]]:
    """Get all LeetCode problem URLs from Python and Java files, and flag files without links."""
    pattern = re.compile(r"^(#|//) (https://leetcode\.com/problems/[^/]+/)")
    urls: dict[str, set[str]] = {}  # url -> set of languages
    missing_files: set[str] = set()

    dir_configs = {
        "python": ("Python", ".py"),
        "java/solution": ("Java", ".java"),
    }

    for dir_name, (lang, suffix) in dir_configs.items():
        dir_path = Path(dir_name)
        if not dir_path.exists():
            continue
        # Scan only top-level files in the directory
        for file_path in dir_path.glob(f"*{suffix}"):
            if file_path.is_file():
                has_url = False
                try:
                    with open(file_path, encoding="utf-8") as f:
                        for line in f:
                            match = pattern.match(line.strip())
                            if match:
                                url = match.group(2)
                                if url not in urls:
                                    urls[url] = set()
                                urls[url].add(lang)
                                has_url = True
                                break
                except Exception as e:
                    click.echo(f"Error reading {file_path}: {e}", err=True)
                if not has_url:
                    missing_files.add(str(file_path))

    return urls, missing_files


@click.group()
def cli():
    """LeetCode CLI tool for fetching problem details and user progress.

    Kudos to https://github.com/akarsh1995/leetcode-graphql-queries for
    providing all of the GraphQL queries used in this tool.
    """
    pass


@cli.command()
@click.argument("url_fragment")
def detail(url_fragment: str):
    """Get details for a specific LeetCode problem by URL fragment (titleSlug)."""
    question = get_question_details(url_fragment)
    click.echo(json.dumps({"data": {"question": question}}, indent=2))


@cli.command()
@click.argument("username", required=False, default="huangsam")
def progress(username: str):
    """Get user progress summary on LeetCode problems."""
    query = """
    query userProgress($username: String!) {
        allQuestionsCount {
            difficulty
            count
        }
        matchedUser(username: $username) {
            problemsSolvedBeatsStats {
                difficulty
                percentage
            }
            submitStatsGlobal {
                acSubmissionNum {
                    difficulty
                    count
                }
            }
        }
    }
    """
    variables = {"username": username}
    data = make_graphql_request(query, variables)
    click.echo(json.dumps(data, indent=2))


@cli.command()
def urls():
    """List all LeetCode problem URLs from Python and Java files in the workspace, with language indicators."""
    urls, missing_files = get_urls()

    click.echo("== LeetCode URLs ==")
    for url in sorted(urls):
        langs = sorted(urls[url])
        lang_str = ", ".join(langs)
        click.echo(f"{url} ({lang_str})")

    if missing_files:
        click.echo("\n== Files without LeetCode URLs ==")
        for file in sorted(missing_files):
            click.echo(file)
    else:
        click.echo("\n== All files contain LeetCode URLs ==")


@cli.command("list")
@click.option("--topic", help="Filter by an exact topic name (case-insensitive).")
@click.option(
    "--difficulty",
    type=click.Choice(["Easy", "Medium", "Hard"], case_sensitive=False),
    help="Filter by difficulty.",
)
def list_solutions(topic: str | None, difficulty: str | None) -> None:
    """List solved problems, optionally filtered by topic and difficulty."""
    problems_json_path = Path("problems.json")
    try:
        with open(problems_json_path, encoding="utf-8") as f:
            problems: list[dict[str, Any]] = json.load(f)
    except FileNotFoundError as e:
        raise click.ClickException("problems.json not found. Run `uv run leetc.py sync` first.") from e
    except (OSError, json.JSONDecodeError) as e:
        raise click.ClickException(f"Could not read {problems_json_path}: {e}") from e

    filtered_problems = [
        problem
        for problem in problems
        if (topic is None or any(topic.casefold() == name.casefold() for name in problem["topics"]))
        and (difficulty is None or problem["difficulty"].casefold() == difficulty.casefold())
    ]
    if not filtered_problems:
        click.echo("No solutions found matching the supplied filters.")
        return

    click.echo(f"Found {len(filtered_problems)} solution(s):")
    for problem in filtered_problems:
        url = f"https://leetcode.com/problems/{problem['slug']}/"
        click.echo(f"{problem['id']}. {problem['title']} | {url}")


@cli.command()
def sync():
    """Sync problems.json and SOLUTIONS.md with the latest solved problems from Python and Java files."""
    problems_json_path = Path("problems.json")

    existing_problems: dict[int, dict[str, Any]] = {}
    if problems_json_path.exists():
        with open(problems_json_path, encoding="utf-8") as f:
            problems_data = json.load(f)
            for problem in problems_data:
                qid = problem["id"]
                existing_problems[qid] = problem

    existing_slugs = {p["slug"] for p in existing_problems.values()}
    click.echo(f"Loaded {len(existing_problems)} problems from cache.")

    urls, _ = get_urls()
    all_slugs = set()
    for url in urls:
        match = re.search(r"https://leetcode.com/problems/([^/]+)/", url)
        if match:
            all_slugs.add(match.group(1))

    new_slugs = all_slugs - existing_slugs
    click.echo(f"Found {len(new_slugs)} new problems to fetch.")

    with httpx.Client(timeout=TIMEOUT) as client:
        for slug in sorted(new_slugs):
            click.echo(f"Fetching details for '{slug}'...")
            try:
                question = get_question_details(slug, client=client)
                if not question:
                    click.echo(f"Warning: Problem '{slug}' not found on LeetCode.", err=True)
                    continue
                qid = int(question["questionFrontendId"])
                problem = {
                    "id": qid,
                    "title": question["title"],
                    "slug": slug,
                    "difficulty": question["difficulty"],
                    "topics": [tag["name"] for tag in question["topicTags"]],
                }
                existing_problems[qid] = problem
                click.echo(f"Fetched {qid}: {problem['title']}")
            except Exception as e:
                click.echo(f"Error fetching {slug}: {e}", err=True)

    # Filter to only problems that exist in source files
    active_problems = {qid: problem for qid, problem in existing_problems.items() if problem["slug"] in all_slugs}

    problems_list = sorted(active_problems.values(), key=lambda x: x["id"])
    with open(problems_json_path, "w", encoding="utf-8") as f:
        json.dump(problems_list, f, indent=2)

    click.echo(f"Updated problems.json with {len(problems_list)} problems.")

    header = """# LeetCode Problems Summary

Here are all of the problems that I have solved on the LeetCode platform:

| Problem Name | ID | Difficulty | Topics |
|--------------|----|------------|--------|
"""
    rows = []
    for problem in problems_list:
        qid = problem["id"]
        title = problem["title"]
        slug = problem["slug"]
        diff = problem["difficulty"]
        topics = ", ".join(problem["topics"])
        url = f"https://leetcode.com/problems/{slug}/"
        row = f"| [{title}]({url}) | {qid} | {diff} | {topics} |"
        rows.append(row)

    new_content = header + "\n".join(rows) + "\n"

    solutions_path = Path("SOLUTIONS.md")
    with open(solutions_path, "w", encoding="utf-8") as f:
        f.write(new_content)

    click.echo("SOLUTIONS.md updated successfully.")


def load_solved_slugs() -> set[str]:
    """Load solved problem slugs from problems.json, if available."""
    problems_json_path = Path("problems.json")
    if not problems_json_path.exists():
        return set()
    try:
        with open(problems_json_path, encoding="utf-8") as f:
            problems: list[dict[str, Any]] = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        raise click.ClickException(f"Could not read {problems_json_path}: {e}") from e
    return {p["slug"] for p in problems if "slug" in p}


class StudyProblem(TypedDict):
    id: int
    title: str
    slug: str
    difficulty: str
    focus: NotRequired[str]


class StudyCategory(TypedDict):
    topic: str
    title: str
    core: list[StudyProblem]
    optional: list[StudyProblem]
    checklist: NotRequired[list[str]]


def load_study_categories() -> dict[str, StudyCategory]:
    """Load all category JSON files from study/."""
    study_dir = Path("study")
    if not study_dir.exists():
        raise click.ClickException("study/ directory not found. Create study/*.json files to use this command.")

    categories: dict[str, StudyCategory] = {}
    for path in sorted(study_dir.glob("*.json")):
        try:
            with open(path, encoding="utf-8") as f:
                data: StudyCategory = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            raise click.ClickException(f"Could not read {path}: {e}") from e
        topic = str(data.get("topic") or path.stem)
        categories[topic] = data
    return categories


@cli.command()
@click.argument("category", required=False)
@click.option(
    "--tier",
    type=click.Choice(["core", "optional", "all"], case_sensitive=False),
    default="all",
    show_default=True,
    help="Filter problems by tier.",
)
@click.option("--unsolved", is_flag=True, help="Show only problems not yet in problems.json.")
@click.option("--random", "pick_random", is_flag=True, help="Pick a single random matching problem for recall.")
def study(category: str | None, tier: str, unsolved: bool, pick_random: bool) -> None:
    """Browse study/*.json recall lists cross-referenced with problems.json."""
    categories = load_study_categories()
    if not categories:
        click.echo("No study/*.json files found.")
        return

    solved_slugs = load_solved_slugs()
    selected_tier = tier.casefold()
    tiers: list[Literal["core", "optional"]] = ["core", "optional"] if selected_tier == "all" else ["core" if selected_tier == "core" else "optional"]

    if category is not None:
        key = category.casefold()
        match_key = next((k for k in categories if k.casefold() == key), None)
        if match_key is None:
            available = ", ".join(sorted(categories))
            raise click.ClickException(f"Unknown study category '{category}'. Available: {available}")
        selected_categories = {match_key: categories[match_key]}
    else:
        selected_categories = categories

    if pick_random:
        candidates: list[tuple[str, Literal["core", "optional"], StudyProblem, bool]] = []
        for topic, data in selected_categories.items():
            for t in tiers:
                for item in data.get(t, []):
                    is_solved = item["slug"] in solved_slugs
                    if unsolved and is_solved:
                        continue
                    candidates.append((topic, t, item, is_solved))
        if not candidates:
            click.echo("No study problems match the supplied filters.")
            return
        topic, t, item, is_solved = random.choice(candidates)
        mark = "x" if is_solved else " "
        url = f"https://leetcode.com/problems/{item['slug']}/"
        click.echo(f"[{mark}] {item['id']}. {item['title']} ({item['difficulty']}) [{topic}/{t}]")
        click.echo(f"    {url}")
        if focus := item.get("focus"):
            click.echo(f"    Focus: {focus}")
        return

    if category is None and not unsolved and selected_tier == "all":
        click.echo("Study categories:")
        topic_width = max(len(t) for t in selected_categories)
        for topic, data in selected_categories.items():
            core = data.get("core", [])
            optional = data.get("optional", [])
            core_done = sum(1 for p in core if p["slug"] in solved_slugs)
            opt_done = sum(1 for p in optional if p["slug"] in solved_slugs)
            click.echo(f"  {topic:<{topic_width}}  {data.get('title', topic):<26} core {core_done}/{len(core)}  optional {opt_done}/{len(optional)}")
        return

    for idx, (topic, data) in enumerate(selected_categories.items()):
        if idx > 0:
            click.echo("")
        click.echo(f"== {data.get('title', topic)} ({topic}) ==")
        shown_any = False
        for t in tiers:
            items = [p for p in data.get(t, []) if not (unsolved and p["slug"] in solved_slugs)]
            if not items:
                continue
            shown_any = True
            click.echo(f"\n[{t.capitalize()}]")
            for item in items:
                mark = "x" if item["slug"] in solved_slugs else " "
                url = f"https://leetcode.com/problems/{item['slug']}/"
                click.echo(f"  [{mark}] {item['id']}. {item['title']} ({item['difficulty']}) | {url}")
                if focus := item.get("focus"):
                    click.echo(f"      {focus}")
        if not shown_any:
            click.echo("  (no matching problems)")
        if category is not None and (checklist := data.get("checklist")):
            click.echo("\n[Checklist]")
            for question in checklist:
                click.echo(f"  - {question}")


if __name__ == "__main__":
    cli()
