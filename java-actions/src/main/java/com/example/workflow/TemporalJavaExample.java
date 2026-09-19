package com.example.workflow;

import io.temporal.activity.ActivityInterface;
import io.temporal.activity.ActivityMethod;
import io.temporal.workflow.WorkflowInterface;
import io.temporal.workflow.WorkflowMethod;

/**
 * Shows the Java-side Temporal contract style for teams that want
 * Java-owned durable workflows. The runnable demo uses the Python worker.
 */
public final class TemporalJavaExample {
 @WorkflowInterface
 public interface BusinessWorkflow {
  @WorkflowMethod String run(String request);
 }
 @ActivityInterface
 public interface EnterpriseActivities {
  @ActivityMethod String execute(String actionJson);
 }
 private TemporalJavaExample(){}
}