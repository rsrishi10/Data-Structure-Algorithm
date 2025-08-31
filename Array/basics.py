"""
Let us say your expense for every month are listed below,
January - 2200
February - 2350
March - 2600
April - 2130
May - 2190
Create a list to store these monthly expenses and using that find out,

"""



def extra (expenses = [2200, 2350, 2600, 2130, 2190]):
    'In Feb, how many dollars you spent extra compare to January?'
    extra = expenses[1] - expenses[0]
    return extra


def total (expenses = [2200, 2350, 2600, 2130, 2190]):
    'Total expense in first quarter (first three months) of the year.'
    total = expenses[0] + expenses[1] + expenses[2]
    return total

def mnth_with_2000(expenses=[2200, 2350, 2600, 2130, 2190]):
    'Find out if you spent exactly 2000 dollars in any month'
    for i in range(len(expenses)):
        if expenses[i] == 2000:
            return True
    return False

def add_june(expenses=[2200, 2350, 2600, 2130, 2190]):
    'June month just finished and your expense is 1980 dollar'
    # expenses.insert(5,1980)
    if len(expenses) == 5:
        expenses.append(1980)
    return expenses

def returned():
    'You returned an item that you bought in a month of April and got a refund of 200$'
    expenses = add_june()
    expenses[3] = expenses[3]-200
    return expenses



#----------------------------------------------------#

def len_list (heros=['spider man','thor','hulk','iron man','captain america']):
    i = 0
    for _ in heros:
        i += 1
    return i
# return len(heros)

def add_last (heros=['spider man','thor','hulk','iron man','captain america']):
    if 'black panther' not in heros:
        heros.append('black panther')
    return heros

def replace ():
    "remove black panther from the list first and then add it after 'hulk'"
    heros = add_last()
    if 'black panther' in heros:
        heros.remove('black panther')
        hulk_index = heros.index('hulk')
        heros.insert(hulk_index + 1, 'black panther')
    return heros

def re_th_hlk_withstrange ():
    'remove thor and hulk from list and replace them with doctor strange'
    heros = replace()
    heros[1:3] = ['doctor strange']
    return heros
        
def sort_alp(heros=['spider man', 'doctor strange', 'black panther', 'iron man', 'captain america']):
    #heros.sort()
    for i in range(len(heros)):
        for j in range(len(heros) - 1):
            if heros[j] > heros[j + 1]:
                heros[j], heros[j + 1] = heros[j + 1], heros[j]
    return heros


if __name__ == "__main__":
    print(extra())
    print(total())
    print(mnth_with_2000())
    print(add_june())
    print(returned())
    print(len_list())
    print(add_last())
    print(replace())
    print(re_th_hlk_withstrange())
    print(sort_alp())
