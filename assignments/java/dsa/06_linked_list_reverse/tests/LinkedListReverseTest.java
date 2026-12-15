public class LinkedListReverseTest {
    static void assertArrayEq(int[] expected, int[] actual) {
        if (!java.util.Arrays.equals(expected, actual)) {
            throw new AssertionError("expected:<" + java.util.Arrays.toString(expected)
                    + "> but was:<" + java.util.Arrays.toString(actual) + ">");
        }
    }

    static LinkedListReverse.ListNode build(int[] values) {
        LinkedListReverse.ListNode head = null;
        for (int i = values.length - 1; i >= 0; i--) {
            head = new LinkedListReverse.ListNode(values[i], head);
        }
        return head;
    }
    static int[] values(LinkedListReverse.ListNode head) {
        int count = 0;
        for (LinkedListReverse.ListNode n = head; n != null; n = n.next) {
            count++;
            if (count > 100) {
                throw new AssertionError("expected:<short list> but was:<cycle?>");
            }
        }
        int[] out = new int[count];
        int i = 0;
        for (LinkedListReverse.ListNode n = head; n != null; n = n.next) {
            out[i++] = n.val;
        }
        return out;
    }
    public static void testEmptyList() {
        assertArrayEq(new int[]{}, values(LinkedListReverse.reverseList(null)));
    }
    public static void testSingleNode() {
        assertArrayEq(new int[]{1}, values(LinkedListReverse.reverseList(build(new int[]{1}))));
    }
    public static void testTwoNodes() {
        assertArrayEq(new int[]{2, 1}, values(LinkedListReverse.reverseList(build(new int[]{1, 2}))));
    }
    public static void testLongerList() {
        assertArrayEq(new int[]{5, 4, 3, 2, 1},
                values(LinkedListReverse.reverseList(build(new int[]{1, 2, 3, 4, 5}))));
    }
    public static void testReversingTwiceRestores() {
        LinkedListReverse.ListNode once = LinkedListReverse.reverseList(build(new int[]{1, 2, 3}));
        LinkedListReverse.ListNode twice = LinkedListReverse.reverseList(once);
        assertArrayEq(new int[]{1, 2, 3}, values(twice));
    }
}
