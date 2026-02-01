#!/usr/bin/python
import sys
import os
import json

# Read the cmd file Section
with open('cmd', 'r', encoding='utf-8') as file:
    cmd = (file.read()).split(';')
print(cmd)


svgW=500
svgH=500

tmpFileName = '#tmp.svg'
outputFileName = 'output.svg'


# Clean tmpfile Section
if os.path.exists(tmpFileName):
    os.remove(tmpFileName)


# Start tmpfile writing Section
with open(tmpFileName, 'w', encoding='utf-8') as file:
            file.write('<svg width=\"' +str(svgW)+ '\" height=\"' +str(svgH)+ '\">\n')

ifError = False


# FUNC DEFINITION PART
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

def dictConvertToKeyEqualValueSyntax(dic):
    result = ''
    for key, value in dic.items():
        result += f"{key}:{value},"
    result = result[:(len(result)-1)] 
    return result


# Syntax function define part
def dot(argList):
    if isIntConvertible(argList[0])&isIntConvertible(argList[1])&isIntConvertible(argList[2]):
        argPos = argList[:4]
        x = int(argPos[0])
        y = int(argPos[1])
        r = int(argPos[2])
        colorHEX = argPos[3]

        if len(argList) > 4:
            argKw = argList[4]
            addtionalWord = json.loads(argKw)
            with open(tmpFileName, 'a', encoding='utf-8') as file:
                file.write('<circle cx=\"' +str(x)+ '\" cy=\"' +str(y)+ '\" r=\"' +str(r)+ '\" fill=\"' +colorHEX+ '\" style=\"' +dictConvertToKeyEqualValueSyntax(addtionalWord)+ '\" />\n')
        elif len(argList) == 4:
            with open(tmpFileName, 'a', encoding='utf-8') as file:
                file.write('<circle cx=\"' +str(x)+ '\" cy=\"' +str(y)+ '\" r=\"' +str(r)+ '\" fill=\"' +colorHEX+ '\" />\n')
        else:
            print("ERROR: dot(" +argList+ "): argument count error")
            ifError = True

    else:
        print("ERROR: dot(" +argList+ "): type error")
        ifError = True
        
def line(argList):
    if isIntConvertible(argList[0])&isIntConvertible(argList[1])&isIntConvertible(argList[2])&isIntConvertible(argList[3])&isIntConvertible(argList[4]):
        argPos = argList[:6]
        x1 = int(argPos[0])
        y1 = int(argPos[1])
        x2 = int(argPos[2])
        y2 = int(argPos[3])
        width = int(argPos[4])
        colorHEX = argPos[5]

        if len(argList) > 6:
            argKw = argList[6]
            addtionalWord = json.loads(argKw)
            with open(tmpFileName, 'a', encoding='utf-8') as file:
                file.write('<line x1=\"' +str(x1)+ '\" y1=\"' +str(y1)+ '\" x2=\"' +str(x2)+ '\" y2=\"' +str(y2)+ '\" stroke-width=\"' +str(width)+ '\" stroke=\"' +colorHEX+ '\" style=\"' +dictConvertToKeyEqualValueSyntax(addtionalWord)+ '\" />\n')
        elif len(argList) == 6:
            with open(tmpFileName, 'a', encoding='utf-8') as file:
                file.write('<line x1=\"' +str(x1)+ '\" y1=\"' +str(y1)+ '\" x2=\"' +str(x2)+ '\" y2=\"' +str(y2)+ '\" stroke-width=\"' +str(width)+ '\" stroke=\"' +colorHEX+ '\" />\n')
        else:
            print("ERROR: line(" +argList+ "): argument count error")
            ifError = True

    else:
        print("ERROR: line(" +argList+ "): type error")
        ifError = True

    
# DETECT PART
cmd_map ={
    "dot": dot,
    'line': line,
}

        
# Main Part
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

        cmd_map[charIterResult](varList)
        # execute command

    else:
        print("ERROR: "+cmd[i]+": syntax error, can't detect function name")
        ifError = True
    i = i + 1

# Finish tmpfile writing Section
with open(tmpFileName, 'a', encoding='utf-8') as file:
            file.write('</svg>')

# Write into outputfile Section
if ifError == True:
    os.remove(tmpFileName)
    sys.exit(1)
else:
    with open(tmpFileName, 'r', encoding='utf-8') as tmpFile:
        with open(outputFileName, 'w', encoding='utf-8') as outputFile:
            outputFile.write(tmpFile.read())

    os.remove(tmpFileName)

