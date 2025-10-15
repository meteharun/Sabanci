#include "BVHTree.h"

BVHTree::BVHTree(){
	this->root = NULL;
}

BVHTree::~BVHTree(){
	DestroyRecursive(this->root);
}

void BVHTree::DestroyRecursive(BVHTreeNode *node)
{
	if (node != NULL)
    {
        DestroyRecursive(node->leftChild);
        DestroyRecursive(node->rightChild);
        delete node;
    }

}


void BVHTree::printNode(ostream &out, BVHTreeNode *node, int level) {
	if (root == nullptr) return;
	for (int i = 0; i < level; i++) {
		out << "  ";
	}
	if (!node->isLeaf) {
		out << "+ branch || ";
		node->aabb.printAABB(out);
		out << endl;
		printNode(out, node->rightChild, level + 1);
		printNode(out, node->leftChild, level + 1);
	}
	else {
		out << "- ";
		if (node->parent) {
			if (node->parent->rightChild == node)
				out << "R ";
			else
				out << "L ";
		}
		out << "- leaf: " << node->name << " || ";
		node->aabb.printAABB(out);
		out << endl;
	}
}

void BVHTree::addBVHMember(AABB objectArea, string name){
	if (this->root == NULL){
		root = new BVHTreeNode(objectArea, name, true);

		map[name] = root;
	}

	else if(this->root->isLeaf == true){
		BVHTreeNode* oldRoot = this->root;

		int minX = min(oldRoot->aabb.minX,objectArea.minX);
		int minY = min(oldRoot->aabb.minY,objectArea.minY);
		int maxX = max(oldRoot->aabb.maxX,objectArea.maxX);
		int maxY = max(oldRoot->aabb.maxY,objectArea.maxY);

		AABB Branch_aabb(minX,minY,maxX,maxY);
		BVHTreeNode *newBranch = new BVHTreeNode(Branch_aabb, "branch", false);
		BVHTreeNode *newNode = new BVHTreeNode(objectArea, name, true);
		oldRoot->isLeaf = true;
		newBranch->rightChild = oldRoot;
		newBranch->leftChild = newNode;
		newNode->parent = newBranch;
		oldRoot->parent = newBranch;
		map[name] = newNode;
		this->root = newBranch;
	}
	else{
		BVHTreeNode *newNode = new BVHTreeNode(objectArea, name, true);

		BVHTreeNode *existingLeaf = root;
		
		while(existingLeaf->isLeaf == false){
			int increaseInRightTreeSize = AABB::unionArea(newNode->aabb, existingLeaf->rightChild->aabb) - existingLeaf->rightChild->aabb.getArea();
			int increaseInLeftTreeSize = AABB::unionArea(newNode->aabb, existingLeaf->leftChild->aabb) - existingLeaf->leftChild->aabb.getArea();

			if(increaseInRightTreeSize < increaseInLeftTreeSize){
				existingLeaf = existingLeaf->rightChild;
			}
			else{
				existingLeaf = existingLeaf->leftChild;
			}
		}
		BVHTreeNode *newBranch = new BVHTreeNode(existingLeaf->aabb + objectArea, "branch", false);
		newBranch->parent = existingLeaf->parent;
		if(existingLeaf->parent->rightChild == existingLeaf){
			existingLeaf->parent->rightChild = newBranch;
		}
		else{
			existingLeaf->parent->leftChild = newBranch;
		}
		newBranch->leftChild = newNode;
		newBranch->rightChild = existingLeaf;

		

		existingLeaf->parent = newBranch;
		newNode->parent = newBranch;
		map[name] = newNode;
		BVHTreeNode*tmpNode = newBranch;
		
		while(tmpNode->parent != NULL){
			tmpNode->parent->aabb = tmpNode->parent->aabb + tmpNode->aabb;
			tmpNode = tmpNode->parent;
		}
		newBranch->parent->aabb = newBranch->parent->aabb + newBranch->aabb;
		
	}

}

void BVHTree::moveBVHMember(string name, AABB newLocation){
	if(root == NULL){
		return;
	}
	if(map.find(name) == map.end()){
		return;
	}
	
	BVHTreeNode *moveNode = map[name];

	
	AABB parent_aabb = moveNode->parent->aabb;

	if(newLocation + parent_aabb != parent_aabb){
		removeBVHMember(name);
		addBVHMember(newLocation,name);
		fixAreas(root);          //update
	}
	else{
		moveNode->aabb = newLocation;
	}
	


}

void BVHTree::removeBVHMember(string name){
	if(map.find(name) == map.end()){
		return;
	}
	
	if(root == NULL){
		return;
	}
	
	
	BVHTreeNode *toRemove = map[name];

	if(toRemove == root){
		delete root;
		root = NULL;
	}


	else if(toRemove->parent->parent == NULL){
		BVHTreeNode *siblingNode;

		if(toRemove->parent->rightChild == toRemove){
			siblingNode = toRemove->parent->leftChild;
		}
		else{
			siblingNode = toRemove->parent->rightChild;
		}
		delete toRemove;
		toRemove = NULL;
		
		siblingNode->parent = NULL;
		map.erase(name);
		this->root = siblingNode;
	}
	else{
		BVHTreeNode *siblingNode;
		if(toRemove->parent->rightChild == toRemove){
			siblingNode = toRemove->parent->leftChild;
		}
		else{
			siblingNode = toRemove->parent->rightChild;
		}

		BVHTreeNode *grandparentNode = toRemove->parent->parent;
		siblingNode->parent = grandparentNode;

		if(grandparentNode->rightChild == toRemove->parent){
			grandparentNode->rightChild = siblingNode;
		}
		else{
			grandparentNode->leftChild = siblingNode;
		}
		map.erase(name);
		delete toRemove;
		siblingNode->parent = grandparentNode;
		toRemove = NULL;
	}

}


void BVHTree::addToCollides(vector<string> &col_vector, BVHTreeNode *node, AABB area ) const{
	if(node == NULL){
		return;
	}
	if(node->aabb.collide(area)){
		if(node->isLeaf){
			col_vector.push_back(node->name);
		}
		else{
			addToCollides(col_vector,node->leftChild,area);
			addToCollides(col_vector,node->rightChild,area);

		}
	}
}


vector<string> BVHTree::getCollidingObjects(AABB area){
	vector<string> col_vec;
	addToCollides(col_vec, this->root,area);
	return col_vec;
}



ostream &operator<<(ostream &out, BVHTree &tree) {
	tree.printNode(out, tree.root, 0);
	return out;
}


/*update*/
void BVHTree::fixAreas(BVHTreeNode* ptr) {
	if(!ptr->isLeaf) {
		fixAreas(ptr->leftChild);
		fixAreas(ptr->rightChild);
		ptr->aabb = ptr->leftChild->aabb + ptr->rightChild->aabb;
	}
}