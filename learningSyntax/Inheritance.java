
public class Inheritance {
    public static void main(String[] args) {
        Dog myDog = new Dog();
        Pig myPig = new Pig();

        myDog.animalSound();
        myPig.animalSound();
    }
}

class Animal {
    int age = 0;
    public void animalSound() {
        System.out.println("The animal makes a sound");
    }
}

class Pig {
    public void animalSound() {
        System.out.println("Sqweel");
    }
}

class Dog {
    public void animalSound() {
        System.out.println("Woof");
    }
}
