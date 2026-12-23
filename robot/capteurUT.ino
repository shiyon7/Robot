#define TRIG_pin 2
#define ECHO_pin 3
#define LED_R 4
#define LED_V 5

String message = "";
int dist = 0;
void setup() {
    pinMode(TRIG_pin, OUTPUT);
    pinMode(ECHO_pin, INPUT);
    pinMode(LED_R, OUTPUT);
    pinMode(LED_V, OUTPUT);
    Serial.begin(9600);
}


void loop() {
    digitalWrite(TRIG_pin, LOW);
    delayMicroseconds(2);
    digitalWrite(TRIG_pin, HIGH);
    delayMicroseconds(10);
    digitalWrite(TRIG_pin, LOW);

    dist = pulseIn(ECHO_pin, HIGH) * 0.034 / 2;

    Serial.println(dist);

    if (Serial.available() > 0) {
         message = Serial.readStringUntil('\n');
    }
    
    if ( message == "rouge") {
        digitalWrite(LED_R, HIGH);
        digitalWrite(LED_V, LOW);
    } else if ( message == "vert") {
        digitalWrite(LED_R, LOW);
        digitalWrite(LED_V, HIGH);
    }
    delay(200);
}