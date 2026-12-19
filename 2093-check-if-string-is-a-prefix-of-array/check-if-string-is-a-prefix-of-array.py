class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        i = 0
        words_so_far = ""
        while i < len(words):

            words_so_far += words[i]

            if words_so_far == s:
                return True

            i += 1

        return False
        