// !!! This is not correct file to run on java. This is compilation of code pieces to understand intefaces

interface IDevice {
	void work();
}

interface IPhone extends IDevice {
	void call();
}

interface ICamera extends IDevice {
	void makePhoto();
}

// 1st option

// Interfaces can handle multiple inheritance 
public class SmartPhone implements Iphone, ICamera {
	void work() {..}
	void call() {..}
	void makePhoto() {..}
}

// 2nd option 

class Phone implements IPhone {
	void work() {
		this.call();
	}
	void call() {
		System.out.println("Calling to somebody");
	}
}
class Camera implements ICamera {
	void work() {
		this.makePhoto();
	}
	void makePhoto() {
		System.out.println("Making photo");
	}
}
class SmartPhone extends Phone implements ICamera {
	// composition - Camera is the part of SmartPhone
	Camera camera;
	void makePhoto() {
		// delegating of the method makePhoto
		camera.makePhoto();
	}
}

// Human uses different devices in different methods

class Human {
	void callSomebody(Phone p) {
	    p.call();
	}
	
	void makePhoto(Camera c) {
		c.makePhoto();
	}
}

// But now with such implementation he/she can use one smartphone for both actions (upcasting)

SmartPhone s = new SmartPhone();
Human human = new Human();

human.callSomebody(s);
human.makePhoto(s);