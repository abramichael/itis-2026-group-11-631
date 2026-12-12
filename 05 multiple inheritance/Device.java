abstract class Device {
	abstract void work();
}

class Phone extends Device{ 
    void call() {
		System.out.print("Calling");
	}
	void work() {
		this.call();
	}
}
class Camera extends Device {
	void make_photo() {
		System.out.print("Making Photo");
	}
	void work(){
		this.make_photo();
	}

// public class SmartPhone extends Phone, Camera - does not supported
