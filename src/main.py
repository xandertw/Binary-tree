from list_manual import IntegerList, selection_sort, linear_search
from bst import BinarySearchTree


def main():
    print("=== Integer Structure Demo ===\n")
    
    n = int(input("Enter N (number of integers, max 200): "))
    if n > 200 or n <= 0:
        print("N must be between 1 and 200")
        return
    
    print(f"Enter {n} integers (space-separated): ")
    numbers = list(map(int, input().split()))
    
    if len(numbers) != n:
        print(f"Error: Expected {n} numbers")
        return
    
    int_list = IntegerList()
    bst = BinarySearchTree()
    
    for num in numbers:
        int_list.add_element(num)
        bst.insert(num)
    
    print("\nUnsorted list:")
    int_list.print_list()
    
    selection_sort(int_list.data, int_list.size)
    
    print("\nSorted list (selection sort):")
    int_list.print_list()
    
    print("\nBST inorder traversal:")
    bst.inorder_traversal()
    
    x = int(input("\nEnter value X to search: "))
    index = linear_search(int_list.data, int_list.size, x)
    
    if index != -1:
        print(f"Linear search for X = {x}:")
        print(f"Found at index {index} (0-based indexing)")
    else:
        print(f"Linear search for X = {x}:")
        print("Not found")


if __name__ == "__main__":
    main()