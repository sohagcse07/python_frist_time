import whisper

model = whisper.load_model("base")

ans = model.transcribe("harvard.wav")

with open ( "output.srt" , "w" , encoding="utf-8") as f:

    for i , segment in enumerate(ans["segment"]):

        start_time = segment["start"]
        end_time = segment["end"]
        text = segment["text"]

        f.write( f"{i + 1 }\n")
        f.write( f"{start_time:.3f} --> {end_time:.3f}\n")
        f.write(f"{text}\n\n")
        
    
print("completite output show on 'output.srt' file.")