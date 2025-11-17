from pyscript import display

mathClub = {'Mergal', 'Aseo', 'Clarisse', 'Franzeska'}
sciClub = {'Mergal', 'Aseo', 'Dolor', 'Bylon'}

display (mathClub | sciClub, target='output1')
display (mathClub & sciClub, target='output2')
display(mathClub, target='output3')
display(sciClub, target='output4')
display (mathClub ^ sciClub, target='output5')

