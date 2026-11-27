def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def divide(a,b):
    return a/b
def perform_op(symbol,a,b):
    if symbol=="+":
        return add(a,b)
    elif symbol=="-":
        return sub(a,b)
    elif symbol=="x":
        return mul(a,b)
    elif symbol=="/":
        return divide(a,b)
    else:
        return None

def main():
    finish = False
    while not finish:
        op=input("enter symbol of operation:")
        x=float(input("enter the first number:"))
        y=float(input("enter the second number:"))
        try:
            result=perform_op(op,x,y)
            if result is None :
                print("valid operation")
            else :
                print("Result:",result)
        except ValueError :
            print("invalid value , pls enter number ")
        except ZeroDivisionError :
            print("Zero Division")
        finally:
            finish = input("Finish ?enter yes to break or no to continue: ").lower()=="y"
main()

