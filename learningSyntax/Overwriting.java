public class Overwriting {
    public static void main(String[] args) {
        Cat cat = new Cat();

        cat.makeSound();
    }
}

class Mamal {
    void makeSound() {
        System.out.println("???");
    }
}

class Cat extends Mamal{
    @Override
    public void makeSound() {
        System.out.println("Miiaaoow");
    }
}