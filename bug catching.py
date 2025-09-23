#catching bugs/errors (debugging)

butterflies = 10
beetles = 12
ladybugs = 20

print('I caught ' + butterflies + ' 🦋 butterflies!')
print('I caught ' + beetles + ' 🪲 beetles!')
print('I caught ' + ladybug + ' 🐞 ladybugs!) 

print('I caught ' + str(total) + ' total bugs!'

#as u can see, there are several errors in this code here. in the line 9, there's a TypeError code cuz "ladybug" is not defined; instead, it should be "Ladybugs".
#line 11 there's a SyntaxError cuz "total" is not used as a variable and it's missed the closing parenthesis. Instead, fix it by using "str(butterflies + beetles + ladybugs)" and add the closing parenthesis at the end of the line."
      
#how to resolve the problem? (fixed code)

butterflies = 10
beetles = 12
ladybugs = 20

print('I caught ' + str(butterflies) + ' 🦋 butterflies!')
print('I caught ' + str(beetles) + ' 🪲 beetles!')
print('I caught ' + str(ladybugs) + ' 🐞 ladybugs!')

print('I caught ' + str(butterflies + beetles + ladybugs) + ' total bugs!')


