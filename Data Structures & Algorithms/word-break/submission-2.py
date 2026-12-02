class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # So in our top down approach, we were recursively trying out every possible slice from a given position
        # And for every valid slice we found, we had to recursively figure out whether everything that comes after it could also be broken into valid words

        # But what if by the time we find a valid slice... we already know whether everything that comes after it can be broken into valid words?
        # That way we don't need to make a recursive call to figure that out... we can just look up the answer

        words = set(wordDict) # We still need our set for quick lookup
        LEN = len(s)

        # Just like our memo in the previous approach, we want to keep track of whether the string can be successfully broken from any given position
        # So dp[i] tells us whether we can break everything from index i till the end of the string into valid words
        # We initially assume that none of these positions can be broken into valid words until we prove otherwise
        dp = [False] * (LEN + 1)

        # Remember in our recursive approach, if start == LEN we would just return True
        # This is because there is nothing left to break at that position... so we can consider it a valid position
        # This is also why our dp array needs to be LEN + 1
        dp[LEN] = True

        # Now the question is... why are we traversing the string backwards?
        # Well at any given position, we depend on knowing whether everything that comes AFTER our current slice can be broken into valid words
        # So if we work backwards, by the time we get to any position, we would have already figured out the answer for every possible position after it
        for start in range(LEN - 1, -1, -1):

            # Just like in our previous approach, we want to try out every possible slice we can form from this position
            # That means we first try using one char from here, then two chars, then three chars etc etc till the end
            for r in range(start + 1, LEN + 1):

                # Now for any slice to lead us to a valid solution, two things need to be true
                # Our current slice needs to be in our dictionary AND everything that comes after it needs to be breakable into valid words

                # But unlike our previous approach, we don't need to recursively call sliceStringFrom(r) to figure out whether the remaining string is valid
                # Because we are traversing backwards... we would have already figured that out and stored the answer in dp[r]
                if s[start:r] in words and dp[r]:

                    # If both are valid, then we have found a successful way to break the string from this position
                    # Remember we don't need every possible slice from here to lead to a valid solution... we just need ONE
                    # So we can mark this position as True and stop checking the other slices
                    dp[start] = True
                    break

            # If none of the slices from this position lead us to a valid solution, dp[start] will just remain False
            # And any position before this one that depends on it will already know that this path leads to a dead end

        # Ultimately what we are interested in is whether we can break the ENTIRE string into valid words
        # And since dp[0] tells us whether everything from index 0 till the end can be broken... that's the answer we want
        return dp[0]