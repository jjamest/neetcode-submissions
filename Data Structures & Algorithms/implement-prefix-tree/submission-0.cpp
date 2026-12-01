class TrieNode {
public:
    unordered_map<char, TrieNode*> children;
    bool marked = false;

    TrieNode() {}
};

class PrefixTree {
public:
    TrieNode* root;

    PrefixTree() {
        root = new TrieNode();
    }
    
    void insert(string word) {
        TrieNode* curr = root;

        for (char c : word) {
            if (!curr->children.contains(c)) {
                curr->children[c] = new TrieNode();
            }
            curr = curr->children[c];
        }

        curr->marked = true;
    }
    
    bool search(string word) {
        TrieNode* curr = root;

        for (char c : word) {
            if (!curr->children.contains(c)) {
                return false;
            }
            curr = curr->children[c];
        }

        return curr->marked;
    }
    
    bool startsWith(string prefix) {
        TrieNode* curr = root;

        for (char c : prefix) {
            if (!curr->children.contains(c)) {
                return false;
            }
            curr = curr->children[c];
        }

        return true;
    }
};
