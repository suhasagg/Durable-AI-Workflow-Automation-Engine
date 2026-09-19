package com.example.workflow;
import static org.junit.jupiter.api.Assertions.*;
import java.util.Map;
import org.junit.jupiter.api.Test;
class ActionControllerTest {
 @Test void idempotentTicket(){
  var c=new ActionController();
  var a=c.execute("create_ticket","acme","same-key",Map.of("priority","high"));
  var b=c.execute("create_ticket","acme","same-key",Map.of("priority","high"));
  assertEquals(a.get("ticket_id"),b.get("ticket_id"));
 }
}