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
    public static ListNode reverseList(ListNode head) {
        LinkedListReverse.ListNode prev = null;
        LinkedListReverse.ListNode curr = head;
        while (curr != null) {
            LinkedListReverse.ListNode nxt = curr.next;
            curr.next = prev;
            prev = curr;
            curr = nxt;
        }
        return prev;
    }
}
