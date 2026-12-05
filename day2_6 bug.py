if __name__=="__main__":
    my_list=list(range(1000))#list是内部函数名，我将其修改为my_list
    for idx in range(len(my_list)-1,-1,-1):
        if my_list[idx]%2==1:
            my_list.pop(idx)
    