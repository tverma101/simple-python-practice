public class LinkedListReverse {
    public static class ListNode {
        int val;
        ListNode next;
        ListNode(int val) {
            this.val = val;
        }
        ListNode(int val, ListNode next) {
            this.val = val;
            this.next = next;
        }
    }
    // head is the first node, or null. Return the new head.
    // Trap: save curr.next before overwriting it.
    public static ListNode reverseList(ListNode head) {
        return head;
    }
}
