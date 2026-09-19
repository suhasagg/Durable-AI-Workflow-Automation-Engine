package com.example.workflow;
import java.time.Instant;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
public class ActionController {
 private final Map<String,Map<String,Object>> idempotency=new ConcurrentHashMap<>();

 @PostMapping("/actions/{action}")
 public Map<String,Object> execute(@PathVariable String action,
   @RequestHeader("X-Tenant-Id") String tenant,
   @RequestHeader("Idempotency-Key") String key,
   @RequestBody Map<String,Object> args) {
   return idempotency.computeIfAbsent(key,k->perform(action,tenant,args));
 }

 private Map<String,Object> perform(String action,String tenant,Map<String,Object> args){
   return switch(action){
    case "get_customer" -> Map.of("customer_id",args.getOrDefault("customer_id","CUST-1001"),
      "name","Contoso","status","active","tenant",tenant);
    case "create_ticket" -> Map.of("ticket_id","T-"+UUID.randomUUID().toString().substring(0,8),
      "status","created","priority",args.getOrDefault("priority","medium"));
    case "send_email" -> Map.of("message_id","M-"+UUID.randomUUID().toString().substring(0,8),
      "status","sent","at",Instant.now().toString());
    case "update_customer_note" -> Map.of("status","updated",
      "customer_id",args.getOrDefault("customer_id","unknown"));
    default -> throw new IllegalArgumentException("unsupported action: "+action);
   };
 }

 @PostMapping("/compensate")
 public Map<String,Object> compensate(@RequestHeader("Idempotency-Key") String key,
    @RequestBody Map<String,Object> payload){
   return idempotency.computeIfAbsent(key,k->Map.of(
     "status","compensated","step_id",payload.getOrDefault("step_id","unknown")));
 }
}