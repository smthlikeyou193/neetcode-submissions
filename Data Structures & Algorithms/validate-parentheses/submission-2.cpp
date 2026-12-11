class Solution {
public:
    bool isValid(string s) {
        stack<char> ans;
        unordered_map<char, char> bracket = {
            {']', '['},
            {'}', '{'},
            {')', '('}
        };
        for (char i : s){
            if (!bracket.count(i)){
                ans.push(i);
            }
            else{
                if (ans.empty() || bracket[i] != ans.top()){
                    return false;
                }
                ans.pop();
            }
        }
        return ans.empty();
    }
};
