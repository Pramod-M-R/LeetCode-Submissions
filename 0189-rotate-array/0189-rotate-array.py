class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n=len(nums)
        if k%n == 0:
            return
        else:
            a=k%n
            nums.reverse()
            l=0
            r=a-1
            while l<r:
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
                r-=1

            l=a
            r=n-1
            while l<r:
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
                r-=1