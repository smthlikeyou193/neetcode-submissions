class Solution {
public:
    bool isAnagram(string s, string t) {
        unordered_map<char, int> str1, str2;
        for (int i=0; i<s.size(); i++){
            if (str1.count(s[i])){
                str1[s[i]] = str1[s[i]] + 1;
            }
            else{
                str1[s[i]] = 1;
            }
        }

        for (int i=0; i<t.size(); i++){
            if (str2.count(t[i])){
                str2[t[i]] = str2[t[i]] + 1;
            }
            else{
                str2[t[i]] = 1;
            }
        }
        if (str1 == str2){
            return true;
        }
        else{
            return false;
        }
    }
};
