class Solution(object):
    def fullJustify(self, words, maxWidth):
        """
        :type words: List[str]
        :type maxWidth: int
        :rtype: List[str]
        """
        result = []
        i = 0
        n = len(words)

        while i < n:
            line_words = []
            letters = 0

            while i < n and letters + len(words[i]) + len(line_words) <= maxWidth:
                line_words.append(words[i])
                letters += len(words[i])
                i += 1

            if i == n or len(line_words) == 1:
                line = " ".join(line_words)
                line += " " * (maxWidth - len(line))
                result.append(line)

            else:
                spaces = maxWidth - letters
                gaps = len(line_words) - 1

                space_each = spaces // gaps
                extra_spaces = spaces % gaps

                line = ""

                for j in range(gaps):
                    line += line_words[j]
                    line += " " * (space_each + (1 if j < extra_spaces else 0))

                line += line_words[-1]
                result.append(line)

        return result