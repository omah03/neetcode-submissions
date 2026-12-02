class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0
        num_true_false_dict = {}
        num_dict = {}
        for num in nums:
            num_true_false_dict[num] = "False"

        for number in nums:
            if num_true_false_dict[number] == "True":
                 continue
            num_true_false_dict[number] = "True"
            num_dict[number] = [number]

            length_forward = 1
            while (number + length_forward) in num_true_false_dict and num_true_false_dict[number+length_forward] == "False":
                num_dict[number].append(number + length_forward)
                num_true_false_dict[number+length_forward] = "True"
                length_forward = length_forward + 1

            length_backwards = 1
            while (number - length_backwards) in num_true_false_dict and num_true_false_dict[number - length_backwards] == "False":
                num_dict[number].append(number - length_backwards)
                num_true_false_dict[number-length_backwards] = "True"
                length_backwards = length_backwards + 1
        return max(len(value) for value in num_dict.values())


        