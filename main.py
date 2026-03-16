from pyscript import document, display


def area(b,h):
    return{'Base':b, 'Height':h}

def calc(u):
    document.getElementById('out').innerHTML=" "
    b=int(document.getElementById('i1').value)
    h=int(document.getElementById('i2').value)
    ar=(b*h)/2
    triangle=area(b,h)
    display(f'Base: {b}\nHeight: {h}\nThe area is: {ar}', target="out")
    display(triangle, target="out")
