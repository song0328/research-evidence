"""Exact RGBA8 replacement on all opaque backgrounds for one pixel."""
def over(bg,fg,alpha):
    return (fg*alpha + bg*(255-alpha) + 127)//255


def flatten(stack):
    # Stack in bottom-to-top order. All inputs are straight RGBA8.
    answers=[]
    for channel in range(3):
        table=list(range(256))
        for layer in stack:
            table=[over(x,layer[channel],layer[3]) for x in table]
        # With one layer the response at white minus that at black is 255-alpha.
        alpha=255-table[255]+table[0]
        if answers and answers[0][1]!=alpha:
            return None
        match=next((fg for fg in range(256)
                    if all(over(x,fg,alpha)==y for x,y in enumerate(table))),None)
        if match is None:
            return None
        answers.append((match,alpha))
    return tuple(x for x,a in answers)+(answers[0][1],)


if __name__=='__main__':
    half=(0,0,0,128)
    assert flatten([half])==half
    assert flatten([half,(4,5,6,255)])==(4,5,6,255)
    assert flatten([half,half]) is None
    for x in (0,3,255):
        print(x,over(over(x,0,128),0,128),over(x,0,192))
    assert all(flatten([(0,0,0,a)])==(0,0,0,a) for a in range(256))
    print('All 256 single black layers, an opaque top and the two-layer obstruction passed.')
