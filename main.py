#!/usr/bin/python
import sys
import os
import json

# read the cmd file, divide text into a list 'cmd'
with open('cmd', 'r', encoding='utf-8') as file:
    cmd = (file.read()).split(';')
print(cmd)


svgW=200
svgH=200

tmpFileName = '#tmp.svg'
outputFileName = 'output.svg'

if os.path.exists(tmpFileName):
    os.remove(tmpFileName)

with open(tmpFileName, 'w', encoding='utf-8') as file:
            file.write('<svg width=\"' +str(svgW)+ '\" height=\"' +str(svgH)+ '\">\n')


ifError = False

def dictConvertToKeyEqualValueSyntax(dic):
    result = ''
    for key, value in dic.items():
        result += f"{key}:{value},"
    result = result[:(len(result)-1)] 
    return result


# FUNC DEFINITION PART
def dot(argList):
    if len(argList) > 4:
        argPos = argList[:4]
        argKw = argList[4]
        x = int(argPos[0])
        y = int(argPos[1])
        r = int(argPos[2])
        colorHEX = argPos[3]
        addWord = json.loads(argKw)
        with open(tmpFileName, 'a', encoding='utf-8') as file:
            file.write('<circle cx=\"' +str(x)+ '\" cy=\"' +str(y)+ '\" r=\"' +str(r)+ '\" fill=\"' +colorHEX+ '\" style=\"' +dictConvertToKeyEqualValueSyntax(addWord)+ '\" />\n')
    elif len(argList) == 4:
        argPos = argList
        x = int(argPos[0])
        y = int(argPos[1])
        r = int(argPos[2])
        colorHEX = argPos[3]
        with open(tmpFileName, 'a', encoding='utf-8') as file:
            file.write('<circle cx=\"' +str(x)+ '\" cy=\"' +str(y)+ '\" r=\"' +str(r)+ '\" fill=\"' +colorHEX+ '\" />\n')
    else:
        print("ERROR: dot(" +argList+ "): syntax error")

#    else:
#        print("ERROR: dot(" +str(x)+ "," +str(y)+ "," +str(r)+ "," +str(colorHEX)+ "): type error")
#        ifError = True

def line(x1,y1,x2,y2,width,colorHEX):
    if (isinstance(x1,int) & isinstance(y1,int) & isinstance(x2,int) & isinstance(y2,int) & isinstance(width,int) & isinstance(colorHEX,str)):
        with open(tmpFileName, 'a', encoding='utf-8') as file:
            file.write('<line x1=\"' +str(x1)+ '\" y1=\"' +str(y1)+ '\" x2=\"' +str(x2)+ '\" y2=\"' +str(y2)+ '\" stroke-width=\"' +str(width)+ '\" stroke=\"' +colorHEX+ '\" />\n')
    else:
        print("ERROR: line(" +str(x1)+ ',' +str(y1)+ ',' +str(x2)+ ',' +str(y2)+ ',' +str(width)+ ',' +colorHEX+ '): type error')
        ifError = True
    
# DETECT PART
cmd_map ={
    "dot": dot,
    'line': line,
}

def isIntConvertible(v):
    try:
        int(v)
        return True
    except (ValueError, TypeError):
        return False

def isDictConvertible(v):
    try:
        json.loads(v)
        return True
    except (ValueError, TypeError):
        return False

def rmCharInStr(txt, char):
    txtList = list(txt)
    txtDelIndex = []
    i = 0
    for i in range(len(txtList)):
        if txt[i] == char:
            txtDelIndex.append(i)
        i += 1

    n = 0
    for n in range(len(txtDelIndex)-1, -1, -1):
        del txtList[txtDelIndex[n]]
    
    return ''.join(txtList)
        
    



i = 0
for i in range(len(cmd)):
    charIterResult = ''
    charIterTime = 0    
    cmdOperateObj = rmCharInStr(cmd[i],'\n')
    for char in cmdOperateObj:
        charIterTime += 1
        if char == "(":
            break
        else:
            charIterResult = charIterResult + char
    # detect each cmd's function name

    if cmdOperateObj == '':
        print('SKIP: blank argument')

    elif ((cmdOperateObj)[len(cmdOperateObj)-1] != ')'):
        print('ERROR: '+cmd[i]+' syntax error: can\'t detect \')\' at the end')
        ifError = True
        
    elif cmd_map[charIterResult]:
        varIterStart = charIterTime
        varIterTime = 0
        varIterResult = ''
        for varIterTime in range(len(cmdOperateObj)-1-varIterStart):
            varIterResult = varIterResult + (cmdOperateObj)[varIterStart+varIterTime]
            varIterTime += 1
        varList = varIterResult.split(',')
        # detect function's input var
        
        #varArray=[]
        #varListItemIndex=0
        #for varListItemIndex in range(len(varList)):
        #    if isIntConvertible(varList[varListItemIndex]):
        #        varArray.append(int(varList[varListItemIndex]))
        #    elif isDictConvertible(varList[varListItemIndex]):
        #       varArray.append(json.loads(varList[varListItemIndex]))
        #    else:
        #        varArray.append(varList[varListItemIndex])
        #    varListItemIndex += 1
        #print(varArray)
        # convert varList into varArray

        cmd_map[charIterResult](varList)
        # execute command

    else:
        print("ERROR: "+cmd[i]+": syntax error, can't detect function name")
        ifError = True
    i = i + 1

with open(tmpFileName, 'a', encoding='utf-8') as file:
            file.write('</svg>')

if ifError == True:
    os.remove(tmpFileName)
    sys.exit(1)
else:
    with open(tmpFileName, 'r', encoding='utf-8') as tmpFile:
        with open(outputFileName, 'w', encoding='utf-8') as outputFile:
            outputFile.write(tmpFile.read())

    os.remove(tmpFileName)

