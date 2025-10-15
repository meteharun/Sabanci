#include "AABB.h"
#include "BVHTreeNode.h"
#include <vector>
#include <iostream>
#include <unordered_map>
#ifndef _BVH_TREE
#define _BVH_TREE

class BVHTree {
private:
	BVHTreeNode *root;
	unordered_map<string, BVHTreeNode *> map;
public:
	BVHTree();
	~BVHTree();
	void BVHTree::fixAreas(BVHTreeNode* ptr);
	void printNode(ostream &out, BVHTreeNode *, int level);
	void addToCollides(vector<string> &col_vector, BVHTreeNode *node, AABB area ) const;
	void addBVHMember(AABB objectArea, string name);
	void moveBVHMember(string name, AABB newLocation);
	void removeBVHMember(string name);
	vector<string> getCollidingObjects(AABB object);
	friend ostream &operator<<(ostream &out, BVHTree &tree);
	vector<string> collide_vector;
	void BVHTree::DestroyRecursive(BVHTreeNode *node);
};

#endif