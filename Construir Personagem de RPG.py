full_dot = '●'
empty_dot = '○'

def create_character(name,streng, intel,char):
    if not isinstance(name, str):
        return 'The character name should be a string'
    elif name == '':
        return 'The character should have a name'
    elif len(name) > 10:
        return 'The character name is too long'
    elif ' ' in name:
        return 'The character name should not contain spaces'

    if not isinstance(streng, int) or not isinstance (intel, int) or not isinstance (char, int):
        return 'All stats should be integers'
    elif streng < 1 or intel < 1 or char < 1:
        return 'All stats should be no less than 1'
    elif streng > 4 or intel > 4 or char > 4:
        return 'All stats should be no more than 4'
    elif (streng + intel + char) != 7:
        return 'The character should start with 7 points'

    STR = (streng * full_dot) + (empty_dot * (10 - streng))
    INT = (intel * full_dot) + (empty_dot * (10 - intel))
    CHA = (char * full_dot) + (empty_dot * (10 - char))

    return name + '\n' + 'STR ' + STR + '\n' + 'INT ' + INT + '\n' + 'CHA ' + CHA