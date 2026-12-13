class TimeMap:

    def __init__(self):
        # {key, []}
        # value is an array of (time, v)
        self.d = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # the value array append (timestamp, value)
        v = (timestamp, value)
        if key in self.d:
            self.d[key].append(v)
        else:
            self.d[key] = [v]

    def get(self, key: str, timestamp: int) -> str:
        # get the value then binary search
        if key not in self.d:
            return ""
        else:
            arr = self.d[key]
            l, r = 0, len(arr) - 1
            closest = -1
            while l <= r:
                mid = (l + r) // 2
                if arr[mid][0] < timestamp:
                    closest = mid
                    l = mid + 1
                elif arr[mid][0] > timestamp:
                    r = mid - 1
                else:
                    closest = mid
                    break
        return arr[closest][1] if closest != -1 else ""