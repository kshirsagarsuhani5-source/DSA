class Solution:
    def isNumber(self, s: str) -> bool:
        s = s.strip()

        digit_seen = False
        dot_seen = False
        exp_seen = False
        digit_after_e = False

        for i in range(len(s)):
            ch = s[i]

            # If character is a digit
            if ch.isdigit():
                digit_seen = True

                if exp_seen:
                    digit_after_e = True

            elif ch == '.':
                if dot_seen or exp_seen:
                    return False

                dot_seen = True

            elif ch == 'e' or ch == 'E':
                if exp_seen or not digit_seen:
                    return False

                exp_seen = True

            elif ch == '+' or ch == '-':
                if i != 0 and s[i - 1] != 'e' and s[i - 1] != 'E':
                    return False

            else:
                return False

        if not digit_seen:
            return False

        if exp_seen and not digit_after_e:
            return False

        return True