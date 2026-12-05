class Solution(object):
    def candyDistribution(self, numAdults, numChildren):
        position = numChildren
        time = 0

        while True:
            childShare = 8
            adultShare = 4

            if position + 1 < childShare:
                adultShare += childShare - (position +1)
                childShare = position + 1

            if numAdults < adultShare:
                childShare += adultShare - numAdults
                numAdults = 0

            else:
                numAdults = numAdults - adultShare

            if position < childShare:
                return time 

            position -= childShare
            time += 5
        

        
        """
        :type numAdults: int
        :type numChildren: int
        :rtype: int
        """
        