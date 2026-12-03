class Logger {
private:
    unordered_map<string, int> stream;
public:
    Logger() {
        
    }
    
    bool shouldPrintMessage(int timestamp, string message) {
        if (!stream.contains(message) || timestamp >= stream[message] + 10) {
            stream[message] = timestamp;

            return true;
        }

        return false;
    }
};

/**
 * Your Logger object will be instantiated and called as such:
 * Logger* obj = new Logger();
 * bool param_1 = obj->shouldPrintMessage(timestamp,message);
 */