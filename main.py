import time

import requests

TOKEN = '9043931146:AAFNgp7f7wvTFFxDrw6kIXz_eWOL8bWDvBk'
URL = f'https://api.telegram.org/bot{TOKEN}/'


def get_updates(offset=None):
    params = {'timeout': 100, 'offset': offset}
    response = requests.get(f'{URL}getUpdates', params=params)
    return response.json()


def send_message(chat_id, text, reply_markup=None):
    payload = {'chat_id': chat_id, 'text': text}
    if reply_markup:
        payload['reply_markup'] = reply_markup
    requests.post(f'{URL}sendMessage', json=payload)


def main():
    print('البوت يعمل الآن...')
    last_update_id = 0
    while True:
        data = get_updates(last_update_id)
        if 'result' in data:
            for update in data['result']:
                last_update_id = update['update_id'] + 1

                message = update.get('message')
                if message and 'text' in message:
                    chat_id = message['chat']['id']
                    text = message['text']

                    if text == '/start':
                        keyboard = [
                            [
                                {'text': 'سحب حوالات', 'callback_data': 'withdraw'},
                                {'text': 'شحن البوت', 'callback_data': 'charge'},
                            ],
                            [
                                {'text': 'إهداء رصيد', 'callback_data': 'gift'},
                                {'text': 'كود هدية', 'callback_data': 'code'},
                            ],
                            [
                                {'text': 'السجل', 'callback_data': 'history'},
                                {
                                    'text': 'الإحالات',
                                    'callback_data': 'referrals',
                                },
                            ],
                            [
                                {
                                    'text': 'التعويض',
                                    'callback_data': 'compensation',
                                },
                                {
                                    'text': 'الألعاب السريعة',
                                    'callback_data': 'games',
                                },
                            ],
                            [
                                {'text': 'الدعم', 'callback_data': 'support'},
                                {'text': 'تحديث', 'callback_data': 'update'},
                            ],
                        ]
                        reply_markup = {'inline_keyboard': keyboard}

                        send_message(
                            chat_id,
                            'أهلاً بك! البوت يعمل. اختر إجراء من القائمة:',
                            reply_markup=reply_markup,
                        )
                    else:
                        send_message(chat_id, f'وصلتني رسالتُك: {text}')

        time.sleep(1)


if __name__ == '__main__':
    main()
