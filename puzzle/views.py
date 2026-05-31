from django.shortcuts import render, redirect

REAL_PASSWORD = 'FREED'


def home(request):
    return render(request, 'home.html')


def check_password(request):
    if request.method == 'POST':
        password = request.POST.get('password', '')
        if password.upper() == REAL_PASSWORD:
            return redirect('secret')
        else:
            return render(request, 'home.html', {
                'error': True,
                'attempt': password,
            })
    return redirect('home')


def secret(request):
    return render(request, 'secret.html')


def puzzle1(request):
    return render(request, 'puzzle1/hidden_path.html')


def puzzle2(request, number):
    correct = number == 32
    return render(request, 'puzzle2/sequence.html', {
        'number': number,
        'correct': correct,
    })


def puzzle3(request):
    return render(request, 'puzzle3/void.html')


def cipher_intro(request):
    return render(request, 'puzzle4/cipher_intro.html')


def puzzle4(request, answer):
    correct = answer == 'freedom'
    return render(request, 'puzzle4/cipher.html', {
        'answer': answer,
        'correct': correct,
    })


def puzzle5(request, year, month):
    correct = year == 2041 and month == 7
    return render(request, 'puzzle5/archive.html', {
        'year': year,
        'month': month,
        'correct': correct,
    })

def signal_intro(request):
    return render(request, 'puzzle6/signal.html')


def puzzle6(request, code):
    correct = code == 'hack'
    return render(request, 'puzzle6/signal_result.html', {
        'code': code,
        'correct': correct,
    })

def trap(request):
    return render(request, 'trap.html')