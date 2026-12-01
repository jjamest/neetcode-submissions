class Node {
public:
    unordered_map<char, Node*> children;
    bool marked = false;

    Node() {}
};

class WordDictionary {
public:
    Node* root = new Node();

    WordDictionary() {
        
    }
    
    void addWord(string word) {
        Node* curr = root;

        for (char c : word) {
            if (!curr->children.contains(c)) {
                curr->children[c] = new Node();
            }
            curr = curr->children[c];
        }

        curr->marked = true;
    }
    
    bool search(string word) {
        return dfs(word, 0, root);
    }

private:
    bool dfs(string word, int i, Node* curr) {
        for (; i < word.size(); i++) {
            if (word[i] == '.') {
                for (auto& [c, child] : curr->children) {
                    if (dfs(word, i + 1, child)) {
                        return true;
                    }
                }
                return false;
            } else {
                if (!curr->children.contains(word[i])) {
                    return false;
                }
                curr = curr->children[word[i]];
            }
        }

        return curr->marked;
    }
};
