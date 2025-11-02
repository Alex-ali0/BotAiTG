
import telebot
from config import Token
from logic_ai import get_class
bot = telebot.TeleBot(Token)

@bot.message_handler(content_types=['photo'])
def photo(message):
    bot.reply_to(message,"секунду...")
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
    class_name,score = get_class(file_name)
    if class_name == "тиранозавр":
        bot.reply_to(message,"Тираннозавр — это род хищных динозавров, живших в конце мелового периода. Его самый известный вид — Tyrannosaurus rex, или тираннозавр рекс, который считается одним из крупнейших наземных хищников в истории.")
    if class_name == "Стегозавр":
        bot.reply_to(message,"Стегозавр — это род крупных травоядных динозавров, который жил в позднем юрском периоде (примерно 155–145 млн лет назад). Он известен своими двумя рядами костных пластин на спине и шипами на хвосте, которые, вероятно, служили для терморегуляции, защиты и демонстрации.")
    if class_name == "Анкилозавр":
        bot.reply_to(message,"Анкилозавр — это род вымерших растительноядных динозавров, известных своим мощным костным бронированием и массивной булавой на конце хвоста. Он относится к группе панцирных динозавров, которые обитали в Северной Америке в позднем меловом периоде, около 70–66 миллионов лет назад. ")
    if class_name == "саркозух":
        bot.reply_to(message,"Саркозух — это вымерший род гигантских крокодиломорфов, которые жили в раннем меловом периоде (примерно 113–112 млн лет назад) на территории современной Африки и Южной Америки.")
bot.polling()
