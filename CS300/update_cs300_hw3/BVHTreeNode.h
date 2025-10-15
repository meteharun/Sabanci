#include <string>
#include "AABB.h"
#ifndef _BVH_TREE_NODE
#define _BVH_TREE_NODE

struct BVHTreeNode{
    BVHTreeNode *parent, *leftChild, *rightChild;
    AABB aabb;
    string name;
    bool isLeaf;
    BVHTreeNode(AABB _aabb, string _name, bool _isLeaf): aabb(_aabb), name(_name), isLeaf(_isLeaf){
        parent = leftChild = rightChild = 0;
    }
};
#endif