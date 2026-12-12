abstract class File {
	abstract void open();
}

class MSWordFile extends File {
    void open() {
        System.out.println("MS Word is running");
	}
}
       
class AudioFile extends File{
    void open() {
        System.out.println("Running audio player");
	}
    
    String transcribate() {
        return "Transcription";
	}
}
     
public class Example {
	public static void main(String [] args) {

		File [] files = new File[2];
		files[0] = new MSWordFile();
		files[1] = new AudioFile();

		for (File file : files) {
			file.open();
		}
		
	}
}
