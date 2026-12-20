class Solution(object):

  def findHighAccessEmployees(self, access_times):
    groups = {}
    for name, time_str in access_times:
      mins = int(time_str[:2]) * 60 + int(time_str[2:])
      if name not in groups:
        groups[name] = []
      groups[name].append(mins)

    ans = []
    for name in groups:
      times = groups[name]
      times.sort()
      for i in range(len(times) - 2):
        if times[i + 2] - times[i] < 60:
          ans.append(name)
          break

    return ans



# -------------------------
# Test Cases
# -------------------------

solution = Solution()

access_times1 = [
    ["a", "0549"],
    ["b", "0457"],
    ["a", "0532"],
    ["a", "0621"],
    ["b", "0540"]
]

access_times2 = [
    ["d", "0002"],
    ["c", "0808"],
    ["c", "0829"],
    ["e", "0215"],
    ["d", "1508"],
    ["d", "1444"],
    ["d", "1410"],
    ["c", "0809"]
]

access_times3 = [
    ["cd", "1025"],
    ["ab", "1025"],
    ["cd", "1046"],
    ["cd", "1055"],
    ["ab", "1124"],
    ["ab", "1120"]
]

print("Test Case 1:", solution.findHighAccessEmployees(access_times1))
print("Test Case 2:", solution.findHighAccessEmployees(access_times2))
print("Test Case 3:", solution.findHighAccessEmployees(access_times3))