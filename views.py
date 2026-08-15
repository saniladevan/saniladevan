from django.shortcuts import render
import ollama

def home(request):
    answer = ""

    if request.method == "POST":
        prompt = request.POST.get("prompt")

        response = ollama.chat(
            model="llama3",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        answer = response["message"]["content"]

    return render(request, "index.html", {"answer": answer})