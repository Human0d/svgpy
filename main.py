#!/usr/bin/python

# read the cmd file, divide text into commands
with open('cmd', 'r', encoding='utf-8') as file:
    cmd = (file.read()).split(';')
print(cmd)

svgW=200
svgH=200
with open('output.svg', 'w', encoding='utf-8') as file:
            file.write('<svg width=\"' +str(svgW)+ '\" height=\"' +str(svgH)+ '\">\n')

# FUNC DEFINITION PART
def dot(x,y,r,colorHEX):

    if (isinstance(x, int) & isinstance(y, int) & isinstance(r,int) & isinstance(colorHEX,str)):
        with open('output.svg', 'a', encoding='utf-8') as file:
            file.write('<circle cx=\"' +str(x)+ '\" cy=\"' +str(y)+ '\" r=\"' +str(r)+ '\" fill=\"' +colorHEX+ '\"/>\n')

    else:
        print("ERROR: dot(" +str(x)+ "," +str(y)+ "," +str(r)+ "): type error")
        return 1

# DETECT PART
cmd_map ={
    "dot": dot,
}

def isIntConvertible(v):
    try:
        int(v)
        return True
    except (ValueError, TypeError):
        return False





i = 0
for i in range(len(cmd)):
    charIterResult = ''
    charIterTime = 0
    for char in cmd[i]:
        charIterTime += 1
        if char == "(":
            break
        else:
            charIterResult = charIterResult + char
    # detect each cmd's function name

    if charIterResult == ('\n' or ''):
        print("func name Iter DONE")
        # end the func name iterate
        
    elif cmd_map[charIterResult]:
        varIterStart = charIterTime
        varIterTime = 0
        varIterResult = ''
        for varIterTime in range(len(cmd[i])-1-varIterStart):
            varIterResult = varIterResult + (cmd[i])[varIterStart+varIterTime]
            varIterTime += 1
        varList = varIterResult.split(',')
        # detect function's input var
        
        varArray=[]
        varListItemIndex=0
        for varListItemIndex in range(len(varList)):
            if isIntConvertible(varList[varListItemIndex]):
                varArray.append(int(varList[varListItemIndex]))
            else:
                varArray.append(varList[varListItemIndex])
            varListItemIndex += 1
        print(varArray)
        # convert varList into varArray

        cmd_map[charIterResult](*varArray)
        # execute command
    else:
        print("ERROR: "+cmd[i]+": syntax error")            
    i = i + 1

with open('output.svg', 'a', encoding='utf-8') as file:
            file.write('</svg>')
