def f5() -> None:
    print('            Beginning f5 function')
    print('            Executing f5 function!')
    print(1/0)
    print('            Ending f5 function')


def f4() -> None:
    print('          Beginning f4 function')
    print('          Executing f4 function: calling f5')
    f5()
    print('          Ending f4 function')

def f3() -> None:
    print('        Beginning f3 function')
    print('        Executing f3 function: calling f4')
    f4()
    print('        Ending f3 function')


def f2() -> None:
    print('      Beginning f2 function')
    print('      Executing f2 function: calling f3')
    try:
        f3()
    except:
        print('      Function f3 had a problem')
    print('      Ending f2 function')


def f1() -> None:
    print('    Beginning f1 function')
    print('    Executing f1 function: calling f2')
    f2()
    print('    Ending f1 function')

def main() -> None:
    print('  Beginning main function')
    print('  Executing main function: calling f1')
    f1()
    print('  Ending main function')


if __name__ == "__main__":
    print('Starting the program')
    main()
    print('Ending the program')
