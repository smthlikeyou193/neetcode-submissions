class MinStack {
public:
    vector<int> s;

    MinStack() {
        this->s = s;
    }
    
    void push(int val) {
        s.push_back(val);
    }
    
    void pop() {
        s.pop_back();
    }
    
    int top() {
        return s.back();
    }
    
    int getMin() {
        int min = s.front();
        for (int i : s){
            if (i<min){
                min = i;
            }
        }
        return min;
    }
};
