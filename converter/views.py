from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
from googletrans import Translator, LANGUAGES
from forex_python.converter import CurrencyRates
from gtts import gTTS
import json

translator = Translator()
currency_rates = CurrencyRates()

def home(request):
    return render(request, 'converter/home.html', {
        'languages': LANGUAGES,
        'currencies': sorted(currency_rates.get_rates('USD').keys())
    })

@csrf_exempt
def translate_ajax(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        text = data.get('text', '')
        dest_lang = data.get('dest_lang', 'en')
        try:
            result = translator.translate(text, dest=dest_lang)
            return JsonResponse({'translated_text': result.text})
        except Exception as e:
            return JsonResponse({'translated_text': f"Error: {e}"})
    return JsonResponse({'error': 'Invalid request'})

@csrf_exempt
def convert_ajax(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        amount = float(data.get('amount', 0))
        from_currency = data.get('from_currency', 'USD')
        to_currency = data.get('to_currency', 'USD')
        try:
            converted = currency_rates.convert(from_currency, to_currency, amount)
            return JsonResponse({'converted_amount': round(converted, 2)})
        except Exception as e:
            return JsonResponse({'converted_amount': f"Error: {e}"})
    return JsonResponse({'error': 'Invalid request'})

def speak(request):
    text = request.GET.get('text', '')
    lang = request.GET.get('lang', 'en')
    if text:
        tts = gTTS(text=text, lang=lang)
        response = HttpResponse(content_type='audio/mpeg')
        tts.write_to_fp(response)
        return response
    return HttpResponse("No text provided", status=400)
