// https://leetcode.com/problems/insert-delete-getrandom-o1/

package solution;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Random;

/**
 * Your RandomizedSet object will be instantiated and called as such:
 * RandomizedSet obj = new RandomizedSet();
 * boolean param_1 = obj.insert(val);
 * boolean param_2 = obj.remove(val);
 * int param_3 = obj.getRandom();
 */
class RandomizedSet {
    private final List<Integer> values;
    private final Map<Integer, Integer> valueToIndex;

    /**
     * Initializes an empty set.
     *
     * <p>Complexity:
     *
     * <ul>
     *     <li>Time: O(1)</li>
     *     <li>Space: O(1)</li>
     * </ul>
     */
    public RandomizedSet() {
        values = new ArrayList<>();
        valueToIndex = new HashMap<>();
    }

    /**
     * Inserts a value to the set. Returns true if the set did not already
     * contain the specified element.
     *
     * <p>Complexity:
     *
     * <ul>
     *     <li>Time: Expected O(1)</li>
     *     <li>Space: O(1) auxiliary; O(n) total set storage</li>
     * </ul>
     */
    public boolean insert(int val) {
        if (valueToIndex.containsKey(val)) {
            return false;
        }
        values.add(val);
        valueToIndex.put(val, values.size() - 1);
        return true;
    }

    /**
     * Removes a value from the set, returning true if it was present. Replaces
     * the removed element with the last element to keep removal constant-time.
     *
     * <p>Complexity:
     *
     * <ul>
     *     <li>Time: Expected O(1)</li>
     *     <li>Space: O(1)</li>
     * </ul>
     */
    public boolean remove(int val) {
        if (!valueToIndex.containsKey(val)) {
            return false;
        }
        int index = valueToIndex.get(val);
        int lastIndex = values.size() - 1;
        int lastItem = values.get(lastIndex);

        values.set(index, lastItem);
        valueToIndex.put(lastItem, index);

        values.remove(lastIndex);

        valueToIndex.remove(val);

        return true;
    }

    /**
     * Returns a uniformly selected value from the non-empty set.
     *
     * <p>Complexity:
     *
     * <ul>
     *     <li>Time: O(1)</li>
     *     <li>Space: O(1)</li>
     * </ul>
     */
    public int getRandom() {
        return values.get(new Random().nextInt(values.size()));
    }
}
