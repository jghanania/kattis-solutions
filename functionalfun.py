# Problem: Functional Fun
# Link: https://open.kattis.com/contests/eo92fp/problems/functionalfun

# Return true if list has duplicates
def hasDuplicates(inputList):
    return len(inputList) != len(set(inputList))

# Try until input stop coming
try:
    while True:
        # Take input and split into list, removing first part (word domain)
        domainInput = input()
        domain = domainInput.split()[1:]

        # Same with codomain
        codomainInput = input()
        codomain = codomainInput.split()[1:]

        # Initialize list for the function input and output
        mappingInput = []
        mappingOutput = []

        # Take input of number of mappings
        n = int(input())

        # Split all mapping into their input and output
        for i in range(n):
            left, right = input().split(' -> ')
            mappingInput.append(left)
            mappingOutput.append(right)

        # Initialize characteristic of function
        injectiv = False
        surjectiv = False

        # If function has duplicates in input, its not a real function
        if hasDuplicates(mappingInput):
            print('not a function')
        
        else:
            # If it doesn't have duplicate in output, its injectiv
            if hasDuplicates(mappingOutput) == False:
                injectiv = True

            # If all parts of the codomain is mapped, its surjectiv
            for n in codomain:
                if n in mappingOutput:
                    surjectiv = True
                else:
                    surjectiv = False
                    break

            # Both are true -> function is bijective
            if surjectiv and injectiv:
                print('bijective')

            # Else print sole charactiristic
            elif surjectiv:
                print('surjective')
            elif injectiv:
                print('injective')

            # If none is true, print its neither
            else:
                print('neither injective nor surjective')


# Handle input not coming anymore
except EOFError:
    pass
