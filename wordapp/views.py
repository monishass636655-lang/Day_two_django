from django.shortcuts import render

def counter(request):
    if request.method == "POST":
        text = request.POST.get("texttocount")

        if text:
            word_count = len(text.split())
            char_count = len(text)
            sentence_count = text.count('.') + text.count('!') + text.count('?')

            return render(request, "counter.html", {
                "word": word_count,
                "char": char_count,
                "sentence": sentence_count,
                "text": text,
                "show_result": True
            })

    return render(request, "counter.html")