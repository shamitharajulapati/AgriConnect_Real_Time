import 'dart:math';
import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import 'package:speech_to_text/speech_to_text.dart' as stt;
import '../../../core/constants/app_colors.dart';
import '../../../services/providers.dart';

class VoiceScreen extends ConsumerStatefulWidget {
  const VoiceScreen({super.key});

  @override
  ConsumerState<VoiceScreen> createState() => _VoiceScreenState();
}

class _VoiceScreenState extends ConsumerState<VoiceScreen> with SingleTickerProviderStateMixin {
  late AnimationController _pulseCtrl;
  bool _isListening = false;
  bool _isProcessing = false;
  String _transcribed = '';
  String _response = '';
  String _selectedLang = 'hi';
  final _textCtrl = TextEditingController();
  final stt.SpeechToText _speech = stt.SpeechToText();
  bool _speechAvailable = false;

  static const _languages = {
    'hi': 'हिंदी',
    'en': 'English',
    'te': 'తెలుగు',
    'ta': 'தமிழ்',
    'kn': 'ಕನ್ನಡ',
    'mr': 'मराठी',
    'gu': 'ગુજરાતી',
    'pa': 'ਪੰਜਾਬੀ',
    'bn': 'বাংলা',
    'ml': 'മലയാളം',
  };

  static const _sampleQueries = {
    'hi': ['टमाटर का भाव क्या है?', 'कौन सी फसल बोयें?', 'आज का मौसम', 'कब बेचूं?', 'MSP क्या है?', 'खाद की सलाह दो', 'किसान लोन कैसे लें?'],
    'en': ['Tomato price today?', 'Which crop to grow?', 'Today\'s weather', 'When to sell?', 'What is MSP?', 'Fertilizer tips', 'Kisan Credit Card loan?'],
    'te': ['టమాట ధర ఏంటి?', 'ఏ పంట వేయాలి?', 'నేటి వాతావరణం', 'ఎప్పుడు అమ్మాలి?', 'MSP అంటే ఏంటి?'],
    'ta': ['தக்காளி விலை?', 'என்ன பயிர்?', 'இன்றைய வானிலை', 'எப்போது விற்பது?', 'MSP என்ன?'],
    'kn': ['ಟೊಮೆಟೊ ಬೆಲೆ?', 'ಯಾವ ಬೆಳೆ?', 'ಇಂದಿನ ಹವಾಮಾನ', 'ಯಾವಾಗ ಮಾರಬೇಕು?'],
    'mr': ['टोमॅटोचा भाव?', 'कोणती पीक?', 'आजचे हवामान', 'केव्हा विकावे?', 'MSP काय आहे?'],
    'gu': ['ટામેટાનો ભાવ?', 'કઈ ખેતી?', 'આજનું હવામાન', 'ક્યારે વેચવું?'],
    'pa': ['ਟਮਾਟਰ ਦਾ ਭਾਅ?', 'ਕਿਹੜੀ ਫਸਲ?', 'ਅੱਜ ਦਾ ਮੌਸਮ', 'ਕਦੋਂ ਵੇਚਣਾ?'],
    'bn': ['টমেটোর দাম?', 'কোন ফসল?', 'আজকের আবহাওয়া', 'কখন বিক্রি?'],
    'ml': ['തക്കാളി വില?', 'ഏത് വിള?', 'ഇന്നത്തെ കാലാവസ്ഥ', 'എപ്പോൾ വിൽക്കണം?'],
  };

  @override
  void initState() {
    super.initState();
    _pulseCtrl = AnimationController(vsync: this, duration: const Duration(milliseconds: 1000))..repeat(reverse: true);
    _initSpeech();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final lang = ref.read(appLangProvider);
      if (_languages.containsKey(lang) && lang != _selectedLang) {
        setState(() => _selectedLang = lang);
      }
    });
  }

  @override
  void dispose() {
    _pulseCtrl.dispose();
    _textCtrl.dispose();
    super.dispose();
  }

  void _submitText(String q) {
    if (q.trim().isEmpty) return;
    _textCtrl.clear();
    setState(() { _transcribed = q.trim(); _isProcessing = true; _response = ''; });
    _fetchRealResponse(q.trim()).then((resp) {
      if (!mounted) return;
      setState(() { _response = resp; _isProcessing = false; });
    });
  }

  // Detect commodity name from query text
  String? _detectCommodity(String ql) {
    const map = {
      'Tomato':   ['tomato','टमाटर','టమాట','தக்காளி','ಟೊಮೆಟೊ','टोमॅटो','ટામેટ','ਟਮਾਟਰ','টমেটো','തക്കാളി'],
      'Onion':    ['onion','प्याज','ఉల్లి','வெங்காயம்','ಈರುಳ್ಳಿ','कांदा','ડુંગળી','ਪਿਆਜ਼','পেঁয়াজ','ഉള്ളി'],
      'Potato':   ['potato','आलू','బంగాళదుంప','உருளைக்கிழங்கு','ಆಲೂ','बटाटा','બટેટ','ਆਲੂ','আলু','ഉരുളക്കിഴ'],
      'Wheat':    ['wheat','गेहूं','గోధుమ','கோதுமை','ಗೋಧಿ','गहू','ઘઉ','ਕਣਕ','গম','ഗോതമ്പ'],
      'Rice':     ['rice','चावल','వరి','அரிசி','ಭತ್ತ','तांदूळ','ચોખ','ਚਾਵਲ','চাল','അരി'],
      'Cotton':   ['cotton','कपास','పత్తి','பருத்தி','ಹತ್ತಿ','कापूस','કપાસ','ਕਪਾਹ','তুলা','പരുത്തി'],
      'Maize':    ['maize','corn','मक्का','మొక్కజొన్న','மக்காச்சோளம்','ಮೆಕ್ಕೆಜೋಳ','मका','મકઈ','ਮੱਕੀ','ভুট্টা','ചോളം'],
      'Soybean':  ['soybean','soyabean','soya','सोयाबीन','సోయాబీన్','சோயா','ಸೋಯಾ','सोयाबीन','સોયા','ਸੋਇਆ','সয়া','സോയ'],
      'Chillies': ['chilli','chillies','chili','मिर्च','మిర్చి','மிளகாய்','ಮೆಣಸು','मिरची','મરચ','ਮਿਰਚ','মরিচ','മുളക'],
      'Groundnut':['groundnut','peanut','मूंगफली','వేరుశనగ','வேர்க்கடலை','ಕಡಲೆ','भुईमूग','મગફળ','ਮੂੰਗਫਲੀ','চিনাবাদাম','നിലക്കടല'],
      'Sugarcane':['sugarcane','गन्ना','చెరకు','கரும்பு','ಕಬ್ಬು','ऊस','શેરડી','ਗੰਨਾ','আখ','കരിമ്പ'],
    };
    for (final entry in map.entries) {
      if (entry.value.any((k) => ql.contains(k))) return entry.key;
    }
    return null;
  }

  // Localized crop names for use in live responses
  static const _cropNames = {
    'Tomato':    {'hi':'टमाटर','en':'Tomato','te':'టమాట','ta':'தக்காளி','kn':'ಟೊಮೆಟೊ','mr':'टोमॅटो','gu':'ટામેટ','pa':'ਟਮਾਟਰ','bn':'টমেটো','ml':'തക്കാളി'},
    'Onion':     {'hi':'प्याज','en':'Onion','te':'ఉల్లి','ta':'வெங்காயம்','kn':'ಈರುಳ್ಳಿ','mr':'कांदा','gu':'ડુંગળી','pa':'ਪਿਆਜ਼','bn':'পেঁয়াজ','ml':'ഉള്ളി'},
    'Potato':    {'hi':'आलू','en':'Potato','te':'బంగాళదుంప','ta':'உருளை','kn':'ಆಲೂ','mr':'बटाटा','gu':'બટેટ','pa':'ਆਲੂ','bn':'আলু','ml':'ഉരുളക്കിഴ'},
    'Wheat':     {'hi':'गेहूं','en':'Wheat','te':'గోధుమ','ta':'கோதுமை','kn':'ಗೋಧಿ','mr':'गहू','gu':'ઘઉ','pa':'ਕਣਕ','bn':'গম','ml':'ഗോതമ്പ'},
    'Rice':      {'hi':'चावल','en':'Rice','te':'వరి','ta':'அரிசி','kn':'ಭತ್ತ','mr':'तांदूळ','gu':'ચોખ','pa':'ਚਾਵਲ','bn':'চাল','ml':'അരി'},
    'Cotton':    {'hi':'कपास','en':'Cotton','te':'పత్తి','ta':'பருத்தி','kn':'ಹತ್ತಿ','mr':'कापूस','gu':'કપાસ','pa':'ਕਪਾਹ','bn':'তুলা','ml':'പരുത്തി'},
    'Maize':     {'hi':'मक्का','en':'Maize','te':'మొక్కజొన్న','ta':'மக்காச்சோளம்','kn':'ಮೆಕ್ಕೆಜೋಳ','mr':'मका','gu':'મકઈ','pa':'ਮੱਕੀ','bn':'ভুট্টা','ml':'ചോളം'},
    'Chillies':  {'hi':'मिर्च','en':'Chillies','te':'మిర్చి','ta':'மிளகாய்','kn':'ಮೆಣಸು','mr':'मिरची','gu':'મરચ','pa':'ਮਿਰਚ','bn':'মরিচ','ml':'മുളക'},
    'Soybean':   {'hi':'सोयाबीन','en':'Soybean','te':'సోయాబీన్','ta':'சோயா','kn':'ಸೋಯಾ','mr':'सोयाबीन','gu':'સોયા','pa':'ਸੋਇਆ','bn':'সয়া','ml':'സോയ'},
    'Groundnut': {'hi':'मूंगफली','en':'Groundnut','te':'వేరుశనగ','ta':'வேர்க்கடலை','kn':'ಕಡಲೆ','mr':'भुईमूग','gu':'મગફળ','pa':'ਮੂੰਗਫਲੀ','bn':'চিনাবাদাম','ml':'നിലക്കടല'},
  };

  String _localCropName(String commodity, String lang) {
    return _cropNames[commodity]?[lang] ?? _cropNames[commodity]?['en'] ?? commodity;
  }

  Future<String> _fetchRealResponse(String q) async {
    final ql = q.toLowerCase();
    final lang = _selectedLang;
    final api = ref.read(apiProvider);
    final state = ref.read(userLocationProvider);
    final commodity = _detectCommodity(ql);

    try {
      if (_containsAny(ql, ['बेच', 'sell', 'when', 'कब', 'అమ్మ', 'விற்', 'ಮಾರ', 'বিক্রি', 'ਵੇਚ', 'विक्री', 'വിൽ'])) {
        if (commodity == null) return 'Name a crop so I can look up its market-based outlook.';
        final advice = await api.fetchProfitAdvice(commodity, state: state);
        final observed = advice.sourceDate?.toLocal().toString().split(' ').first;
        return '${advice.reason} Current recorded price: ₹${advice.currentPrice.toStringAsFixed(0)}/quintal. '
            'Projected price: ₹${advice.projectedPrice.toStringAsFixed(0)}/quintal. '
            '${observed == null ? '' : 'Market observations through $observed. '}This is an estimate, not a guaranteed return.';
      }

      if (_containsAny(ql, ['फसल','खेती','बोना','crop','grow','plant','sow','పంట','வேயాలి','பயிர்','ಬೆಳೆ','ফসল','চাষ','ਫਸਲ','ਖੇਤੀ','വിള'])) {
        return 'Open Crop Recommendations and enter your soil type, season, and typical rainfall. The results use current market observations for your selected state.';
      }

      if (_containsAny(ql, ['मौसम','बारिश','weather','rain','temperature','forecast','వాతావరణ','வானிலை','ಹವಾಮಾನ','আবহাওয়া','ਮੌਸਮ','കാലാവസ്ഥ'])) {
        final weather = await ref.read(weatherProvider.future);
        return 'Current weather for $state: ${weather.temperature}°C, ${weather.humidity}% humidity, ${weather.description}. This is current conditions, not a multi-day forecast.';
      }

      if (_containsAny(ql, ['msp','minimum','support','government','सरकार','न्यूनतम','pm kisan','kisan','ప్రభుత్వ','அரசு','ಸರ್ಕಾರ','সরকার','ਸਰਕਾਰ','ಖாத','खाद','fertilizer','manure','urea','dap','loan','credit','लोन','ऋण','kcc','scheme','yojana'])) {
        return 'A current verified government or scheme information source is not connected, so I cannot give a current figure for that.';
      }

      final isPriceQuery = _containsAny(ql, ['भाव','दाम','price','rate','cost','कीमत','मूल्य','ధర','రేటు','எంత','விலை','ಬೆಲೆ','ভাও','দাম','ਕਿੰਮਤ','ભાવે','വില']);
      final isMarketQuery = _containsAny(ql, ['mandi','market','मंडी','बाजार','మార్కెట్','மார்கெட்','ಮಾರುಕಟ್ಟೆ','বাজার','ਮੰਡੀ','മാർക്കറ്റ്']);
      final prices = await api.fetchMarketPrices(
        state: state,
        commodity: commodity,
        limit: 50,
      );
      if (prices.isEmpty) {
        return commodity == null
            ? 'No market observations are available for $state right now.'
            : 'No market observation is available for $commodity in $state right now.';
      }
      if (DateTime.now().difference(prices.first.date).inDays > 3) {
        return 'The latest market record for $state is older than three days, so I will not present it as current.';
      }
      if (isPriceQuery && commodity != null) {
        final p = prices.first;
        final observed = p.date.toLocal().toString().split(' ').first;
        return '📡 Latest Agmarknet observation:\n'
            '${_buildLivePriceAnswer(_localCropName(p.commodity, lang), '₹${p.modalPrice.toInt()}', p.market, p.state, observed, lang)}';
      }
      if (isMarketQuery || isPriceQuery) {
        return '📡 Latest Agmarknet observations for $state:\n${_buildMarketOverview(prices, lang)}';
      }
      return 'I can look up current market prices, weather conditions, or a crop price outlook. Ask about one of those.';
    } catch (error) {
      final detail = error.toString().replaceFirst('Exception: ', '');
      return 'Live information could not be loaded: $detail';
    }
  }
  String _buildLivePriceAnswer(String commodity, String modal, String market, String state, String date, String lang) {
    final templates = {
      'hi': '$commodity का दर्ज मोडल भाव ($date) $modal/क्विंटल है।\nमंडी: $market, $state 📊\n(स्रोत: Agmarknet)',
      'en': '$commodity recorded modal price on $date: $modal/quintal\nMarket: $market, $state 📊\n(Source: Agmarknet)',
      'te': '$commodity నమోదైన మోడల్ ధర ($date): $modal/క్వింటల్\nమార్కెట్: $market, $state 📊',
      'ta': '$commodity பதிவான மோடல் விலை ($date): $modal/குவிண்டால்\nசந்தை: $market, $state 📊',
      'kn': '$commodity ದಾಖಲಾದ ಮೋಡಲ್ ಬೆಲೆ ($date): $modal/ಕ್ವಿಂಟಾಲ್\nಮಾರ್ಕೆಟ್: $market, $state 📊',
      'mr': '$commodity नोंदवलेला मोडल भाव ($date): $modal/क्विंटल\nबाजार: $market, $state 📊',
      'gu': '$commodity નોંધાયેલ મોડલ ભાવ ($date): $modal/ક્વિ\nબજાર: $market, $state 📊',
      'pa': '$commodity ਦਰਜ ਮੋਡਲ ਭਾਅ ($date): $modal/ਕੁਇੰਟਲ\nਮੰਡੀ: $market, $state 📊',
      'bn': '$commodity নথিভুক্ত মডেল দর ($date): $modal/কুইন্টাল\nবাজার: $market, $state 📊',
      'ml': '$commodity രേഖപ്പെടുത്തിയ മോഡൽ വില ($date): $modal/ക്വിന്റൽ\nമാർക്കറ്റ്: $market, $state 📊',
    };
    return templates[lang] ?? templates['en']!;
  }

  String _buildMarketOverview(List<dynamic> prices, String lang) {
    final lines = prices.take(3).map((p) => '• ${p.commodity}: ₹${p.modalPrice.toInt()}${_perQtlLabel(lang)} (${p.market}, ${p.state}, ${p.date.toLocal().toString().split(' ').first})').join('\n');
    final headers = {
      'hi': 'आज के ताज़ा मंडी भाव:\n$lines\n(स्रोत: Agmarknet) 📊',
      'en': 'Latest recorded market prices:\n$lines\n(Source: Agmarknet) 📊',
      'te': 'నేటి మార్కెట్ ధరలు:\n$lines\n(మూలం: Agmarknet) 📊',
      'ta': 'இன்றைய சந்தை விலைகள்:\n$lines\n(ஆதாரம்: Agmarknet) 📊',
      'kn': 'ಇಂದಿನ ಮಾರ್ಕೆಟ್ ಬೆಲೆ:\n$lines\n(ಮೂಲ: Agmarknet) 📊',
      'mr': 'आजचे बाजारभाव:\n$lines\n(स्रोत: Agmarknet) 📊',
      'gu': 'આજના બજાર ભાવ:\n$lines\n(સ્ત્રોત: Agmarknet) 📊',
      'pa': 'ਅੱਜ ਦੇ ਮੰਡੀ ਭਾਅ:\n$lines\n(ਸਰੋਤ: Agmarknet) 📊',
      'bn': 'আজকের বাজার দর:\n$lines\n(উৎস: Agmarknet) 📊',
      'ml': 'ഇന്നത്തെ വിപണി വില:\n$lines\n(ഉറവിടം: Agmarknet) 📊',
    };
    return headers[lang] ?? headers['en']!;
  }

  String _perQtlLabel(String lang) {
    const m = {
      'hi':'/क्विंटल','en':'/qtl','te':'/క్వి','ta':'/குவி','kn':'/ಕ್ವಿ',
      'mr':'/क्विं','gu':'/ક્વિ','pa':'/ਕੁਇੰ','bn':'/কুই','ml':'/ക്വി',
    };
    return m[lang] ?? '/qtl';
  }

  bool _containsAny(String text, List<String> keywords) {
    return keywords.any((k) => text.contains(k));
  }

  Future<void> _initSpeech() async {
    _speechAvailable = await _speech.initialize(
      onError: (_) => setState(() => _isListening = false),
    );
  }

  static const _langCodes = {
    'hi': 'hi_IN', 'en': 'en_IN', 'te': 'te_IN', 'ta': 'ta_IN',
    'kn': 'kn_IN', 'mr': 'mr_IN', 'gu': 'gu_IN', 'pa': 'pa_IN',
    'bn': 'bn_IN', 'ml': 'ml_IN',
  };

  void _startListening() {
    if (!_speechAvailable) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Voice not available. Type your question below.')),
      );
      return;
    }
    setState(() { _isListening = true; _response = ''; _transcribed = ''; });
    final localeId = _langCodes[_selectedLang] ?? 'en_IN';
    _speech.listen(
      onResult: (result) {
        setState(() => _transcribed = result.recognizedWords);
        if (result.finalResult && result.recognizedWords.isNotEmpty) {
          setState(() { _isListening = false; _isProcessing = true; });
          _speech.stop();
          _fetchRealResponse(result.recognizedWords).then((resp) {
            if (!mounted) return;
            setState(() { _response = resp; _isProcessing = false; });
          });
        }
      },
      localeId: localeId,
      listenMode: stt.ListenMode.confirmation,
      cancelOnError: true,
    );
    // Auto-stop after 8 seconds if no final result
    Future.delayed(const Duration(seconds: 8), () {
      if (_isListening && mounted) {
        _speech.stop();
        setState(() => _isListening = false);
        if (_transcribed.isNotEmpty) {
          setState(() => _isProcessing = true);
          _fetchRealResponse(_transcribed).then((resp) {
            if (!mounted) return;
            setState(() { _response = resp; _isProcessing = false; });
          });
        }
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    final s = ref.watch(appStringsProvider);
    // Always sync voice language with app language
    final appLang = ref.watch(appLangProvider);
    if (_languages.containsKey(appLang) && appLang != _selectedLang) {
      _selectedLang = appLang;
    }
    return Scaffold(
      appBar: AppBar(
        title: Text(s.voiceTitle),
        leading: IconButton(icon: const Icon(Icons.close, color: Colors.white), onPressed: () => context.pop()),
      ),
      body: Container(
        decoration: const BoxDecoration(
          gradient: LinearGradient(begin: Alignment.topCenter, end: Alignment.bottomCenter, colors: [AppColors.background, Color(0xFFE8F5E9)]),
        ),
        child: SafeArea(
          child: Column(
            children: [
              // Language selector
              Padding(
                padding: const EdgeInsets.all(12),
                child: SingleChildScrollView(
                  scrollDirection: Axis.horizontal,
                  child: Row(
                    children: _languages.entries.map((e) {
                      final sel = e.key == _selectedLang;
                      return Padding(
                        padding: const EdgeInsets.only(right: 6),
                        child: ChoiceChip(
                          label: Text(e.value),
                          selected: sel,
                          onSelected: (_) {
                            setState(() => _selectedLang = e.key);
                            ref.read(appLangProvider.notifier).state = e.key;
                          },
                          selectedColor: AppColors.primary,
                          labelStyle: TextStyle(color: sel ? Colors.white : AppColors.textPrimary, fontSize: 12),
                        ),
                      );
                    }).toList(),
                  ),
                ),
              ),
              Expanded(
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    // Mic button with animations
                    GestureDetector(
                      onTap: (!_isListening && !_isProcessing) ? _startListening : null,
                      child: Stack(
                        alignment: Alignment.center,
                        children: [
                          if (_isListening)
                            AnimatedBuilder(
                              animation: _pulseCtrl,
                              builder: (_, __) => Container(
                                width: 160 + _pulseCtrl.value * 40,
                                height: 160 + _pulseCtrl.value * 40,
                                decoration: BoxDecoration(
                                  color: AppColors.primary.withOpacity(0.1 - _pulseCtrl.value * 0.05),
                                  shape: BoxShape.circle,
                                ),
                              ),
                            ),
                          if (_isListening)
                            AnimatedBuilder(
                              animation: _pulseCtrl,
                              builder: (_, __) => Container(
                                width: 130 + _pulseCtrl.value * 20,
                                height: 130 + _pulseCtrl.value * 20,
                                decoration: BoxDecoration(
                                  color: AppColors.primary.withOpacity(0.15 - _pulseCtrl.value * 0.05),
                                  shape: BoxShape.circle,
                                ),
                              ),
                            ),
                          AnimatedContainer(
                            duration: const Duration(milliseconds: 300),
                            width: _isListening ? 110 : 90,
                            height: _isListening ? 110 : 90,
                            decoration: BoxDecoration(
                              gradient: LinearGradient(
                                colors: _isListening
                                    ? [Colors.red.shade400, Colors.red.shade700]
                                    : [AppColors.primaryLight, AppColors.primary],
                              ),
                              shape: BoxShape.circle,
                              boxShadow: [BoxShadow(color: (_isListening ? Colors.red : AppColors.primary).withOpacity(0.4), blurRadius: 20, spreadRadius: 4)],
                            ),
                            child: Icon(
                              _isListening ? Icons.mic : Icons.mic_none,
                              color: Colors.white,
                              size: 44,
                            ),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(height: 24),
                    Text(
                      _isListening ? s.voiceListening : _isProcessing ? s.voiceProcessing : s.voiceTapSpeak,
                      style: TextStyle(
                        fontSize: 18,
                        fontWeight: FontWeight.w600,
                        color: _isListening ? Colors.red : AppColors.textPrimary,
                      ),
                    ).animate(target: _isListening ? 1 : 0).fadeIn(),
                    if (_transcribed.isNotEmpty) ...[
                      const SizedBox(height: 24),
                      Container(
                        margin: const EdgeInsets.symmetric(horizontal: 32),
                        padding: const EdgeInsets.all(14),
                        decoration: BoxDecoration(
                          color: Colors.white,
                          borderRadius: BorderRadius.circular(14),
                          boxShadow: [BoxShadow(color: Colors.black.withOpacity(0.06), blurRadius: 8)],
                        ),
                        child: Row(
                          children: [
                            const Icon(Icons.person, color: AppColors.primary, size: 18),
                            const SizedBox(width: 8),
                            Expanded(child: Text(_transcribed, style: const TextStyle(fontSize: 14, color: AppColors.textPrimary))),
                          ],
                        ),
                      ).animate().fadeIn().slideY(begin: 0.2),
                    ],
                    if (_isProcessing)
                      Padding(
                        padding: const EdgeInsets.only(top: 16),
                        child: Row(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: List.generate(3, (i) => Container(
                            margin: const EdgeInsets.symmetric(horizontal: 3),
                            width: 8,
                            height: 8,
                            decoration: const BoxDecoration(color: AppColors.primary, shape: BoxShape.circle),
                          ).animate(onPlay: (c) => c.repeat()).moveY(begin: 0, end: -6, duration: 400.ms, delay: Duration(milliseconds: 150 * i), curve: Curves.easeInOut).then().moveY(begin: -6, end: 0, duration: 400.ms)),
                        ),
                      ),
                    if (_response.isNotEmpty) ...[
                      const SizedBox(height: 16),
                      Container(
                        margin: const EdgeInsets.symmetric(horizontal: 32),
                        padding: const EdgeInsets.all(14),
                        decoration: BoxDecoration(
                          gradient: LinearGradient(colors: [AppColors.primary.withOpacity(0.08), AppColors.primary.withOpacity(0.03)]),
                          borderRadius: BorderRadius.circular(14),
                          border: Border.all(color: AppColors.primary.withOpacity(0.2)),
                        ),
                        child: Row(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            const Icon(Icons.smart_toy, color: AppColors.primary, size: 18),
                            const SizedBox(width: 8),
                            Expanded(child: Text(_response, style: const TextStyle(fontSize: 14, height: 1.5))),
                          ],
                        ),
                      ).animate().fadeIn(duration: 400.ms).slideY(begin: 0.2),
                    ],
                  ],
                ),
              ),
              // Custom text input
              Padding(
                padding: const EdgeInsets.fromLTRB(16, 0, 16, 8),
                child: Row(children: [
                  Expanded(
                    child: TextField(
                      controller: _textCtrl,
                      decoration: InputDecoration(
                        hintText: s.voiceTypeHint,
                        hintStyle: const TextStyle(color: AppColors.textHint, fontSize: 13),
                        filled: true,
                        fillColor: Colors.white,
                        border: OutlineInputBorder(borderRadius: BorderRadius.circular(24), borderSide: BorderSide.none),
                        contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                      ),
                      onSubmitted: _submitText,
                    ),
                  ),
                  const SizedBox(width: 8),
                  GestureDetector(
                    onTap: () => _submitText(_textCtrl.text),
                    child: Container(
                      width: 42, height: 42,
                      decoration: const BoxDecoration(color: AppColors.primary, shape: BoxShape.circle),
                      child: const Icon(Icons.send_rounded, color: Colors.white, size: 20),
                    ),
                  ),
                ]),
              ),
              // Sample queries
              Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(s.voiceTrySaying, style: const TextStyle(color: AppColors.textSecondary, fontSize: 12, fontWeight: FontWeight.w500)),
                    const SizedBox(height: 6),
                    Wrap(
                      spacing: 8,
                      runSpacing: 8,
                      children: (_sampleQueries[_selectedLang] ?? []).map((q) => GestureDetector(
                            onTap: () {
                              setState(() { _transcribed = q; _isProcessing = true; _response = ''; });
                              _fetchRealResponse(q).then((resp) {
                                if (!mounted) return;
                                setState(() { _response = resp; _isProcessing = false; });
                              });
                            },
                            child: Container(
                              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                              decoration: BoxDecoration(
                                color: AppColors.primary.withOpacity(0.08),
                                borderRadius: BorderRadius.circular(20),
                                border: Border.all(color: AppColors.primary.withOpacity(0.2)),
                              ),
                              child: Text(q, style: const TextStyle(fontSize: 12, color: AppColors.primary)),
                            ),
                          )).toList(),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
