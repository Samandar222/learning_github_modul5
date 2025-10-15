from dataclasses import dataclass

# iterable => sequences => list tuple set ....  => __iter__
# iterator  => __iter__ , __next__


# numbers = range(1,101)

# iterator = iter(numbers)


# print(iterator.__next__())
# print(iterator.__next__())
# print(iterator.__next__())
# print(iterator.__next__())
# print(iterator.__next__())
# print(iterator.__next__())


# print(next(iterator))

# # for i in iterator:
# #     print(i)
# iterator = iter(numbers)

# while True:
#     try:
#         print(next(iterator))  
#     except StopIteration:
#         break



# @dataclass
# class Counter:
#     limit : int 
#     count : int = 1
    
    
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.count > self.limit:
#             raise StopIteration
#         else:
#             temp = self.count # 1
#             self.count += 1
#             return temp
        
# counter = Counter(limit = 20)

# for i in counter:
#     print(i)
#




# infinitive counter
# @dataclass
# class Counter:
#     count : int = 1
    
    
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         temp = self.count
#         self.count += 1 
#         return temp
        
# counter = Counter()

# for i in counter:
#     print(i)


# if count > limit:
#     exit()



# range(1,10)

# @dataclass
# class MyRange:
#     stop :int
#     start : int = 0
#     step : int = 1
    
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.step > 0: # (1, 10 ,1)
#             if self.start >= self.stop:
#                 raise StopIteration
            
#             temp = self.start
#             self.start += self.step
#             return temp
        
#         else: # DESC (10,1,-2)
#             if self.start <= self.stop:
#                 raise StopIteration
#             temp = self.start
#             self.start += self.step
#             return temp
        
        
# # my_range = MyRange(stop = 10) # done !


# # my_range = MyRange(start = 2 , stop = 101, step = 11)

# my_range = MyRange(start=10,stop=0,step=-1)
    
# for i in my_range:
#     print(i)


def read_lines():
    with open("data.txt") as file:
        for line in file:
            yield line.strip()


for line in read_lines():
    print(line, end="")