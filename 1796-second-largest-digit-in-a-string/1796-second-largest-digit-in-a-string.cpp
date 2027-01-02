class Solution {
public:
    int secondHighest(string s) {
        string temp;
        for (char c : s) {
            if (c >= 48 && c <= 57) {
                temp += c;
            }
        }
        sort(temp.begin(), temp.end());
        temp.erase(unique(temp.begin(), temp.end()), temp.end());
        if (temp.size() < 2) {
            return -1;
        }
        return temp[temp.size() - 2] - '0';
    }
};