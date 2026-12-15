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
    // head is the first node, or null for an empty list.
    // Return the new head of the reversed list.
    public static ListNode reverseList(ListNode head) {
        return head;
    }
}
