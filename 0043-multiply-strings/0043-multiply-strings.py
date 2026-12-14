class Solution(object):
    def multiply(self, num1, num2):

        result = [0] * (len(num1) + len(num2))

        for i in range(len(num1)-1, -1, -1):
            for j in range(len(num2)-1, -1, -1):
                mul = int(num1[i]) * int(num2[j])
                result[i+j+1] += mul

        for i in range(len(result)-1, 0, -1):
            result[i-1] += result[i] // 10
            result[i] %= 10

        return ''.join(map(str, result)).lstrip('0') or '0'