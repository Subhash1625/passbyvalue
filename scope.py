# def fn_1():
#     a=100 #local variable
#     print("inside the block",a)
#     a+=100
#     print("inside the block",a)
# fn_1()
# #print("outside the block",a)
# def fn_2():
#     print("new block",a)

# fn_2()

# global variables
# x="hello" # global variable
# print("before update outside",x)
# x*=2  # global space updation
# print("after update outside",x)
# def fn_1():
#     print("inside",x)
# #    x*=3  # local space updation
#     print("after update inside",x)

# fn_1()
# for i in range(5):
#     print("inside of a loop",x)


# shadowing o0f variables

# x="global variable"

# print("outside",x)  # o/p;:-global variable
# def fn_1():
#     x="local variable"
#     print("inside",x) # o/p:-local variable

# fn_1()
# print("outside",x) # o/p:-global variable
#enclosed variables
def fn_1():
    x="outer local variable"
    print("fn_1",x)
#    x*=2
    print("fn_1",x)
    def fn_2():
        nonlocal x
        print("fn_2",x)
        
        x*=3
        print("fn_2",x)
    fn_2()
fn_1()








