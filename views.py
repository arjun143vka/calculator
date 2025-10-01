from django.shortcuts import render

# Create your views here.
def home(request):
    result=0
    ch=''
    if request.method=='POST':
        n1=request.POST.get('num1')
        n2=request.POST.get('num2')
        ch=request.POST.get('op')
        n1=int(n1)
        n2=int(n2)
        try:
            if ch=='+':
                result=n1+n2
            elif ch=='-':
                 result=n1-n2
            elif ch=='x':
                 result=n1*n2
            elif ch=='/':
                 result=n1/n2
            elif ch=='%':
                 result=n1%n2
        except ValueError:
                result="Invalid Operation"

    return render(request,'index.html', {'result':result , 'operation':ch})
