class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        neg = n<0
            
        n=abs(n)
        lucky=1
        while n > 0:
            if n%2==1:
                lucky*=x
            x*=x
            n//=2
        if neg :
            return 1/lucky    
        return lucky            