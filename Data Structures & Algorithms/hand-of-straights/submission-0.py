class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # [1,2,2,2,3,3,3,4,4,4,5] = [1,2,3,4], [2,3,4,5], [2,3,4] so false

        # So if we start off at 1 and we are supposed to make a group of 4, we need to find a 2, 3 and 4 somewhere in the array
        # Once we find them, we essentially want to remove them from our array and do the same thing with whatever is left

        # But does it matter what card we start with? Well tehcnically the smallest card has to belong to some group
        # And since there is nothing smaller than it, it has to be the start of that group
        # So there really isnt much of a decision to make here.. either we can form that next group or we cant

        # Definitely need sorting to get us some kind of order
        # If multiple duplicates.. we need a way to remember all of them.. so thats where our map comes in?
        hand.sort()

        A = {}
        for card in hand: A[card] = 1 + A.get(card, 0)

        for card in hand:
            # We could have already used this card while forming some other group, so we don't want to incorrectly attempt to use it and cause our code to fail unecessarily
            if A[card] == 0: continue

            # From here, can we find enough consecutive cards to make up our groupSize?
            count = 0
            while A.get(card, None) != None and A[card] > 0:
                A[card] -= 1
                card += 1

                count += 1
                if count == groupSize: break

            # If at any point we couldnt find the next card before reaching groupSize, then we want to return false
            # Because how else would we have gotten rid of the card we started with?
            else:
                return False

        return True