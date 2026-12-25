// What LeetCode puts in front of a solution: the standard library, the node
// types, and the function one problem hands you. With this included first,
// every C++ solution in LeetCode/ compiles on its own.

#include <bits/stdc++.h>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int x = 0, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(x), left(l), right(r) {}
};

struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x = 0, ListNode* n = nullptr) : val(x), next(n) {}
};

class Node {
public:
    int val = 0;
    vector<Node*> children;
    Node() {}
    Node(int x) : val(x) {}
    Node(int x, vector<Node*> c) : val(x), children(c) {}
};

int guess(int);
