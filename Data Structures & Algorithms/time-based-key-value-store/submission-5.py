class TimeMap:
    from collections import defaultdict
    def __init__(self):
        self.key_value_pairs = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.key_value_pairs[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        cur_list = self.key_value_pairs[key] 
        if not cur_list:
            return ""
        l, r =0, len(cur_list)-1 

        while l<r:
            m = l + (r-l+1)//2 
            if cur_list[m][1] <= timestamp:
                l = m
            else: 
                r = m -1 
        
        return cur_list[l][0] if cur_list[l][1] <= timestamp else ""
                

