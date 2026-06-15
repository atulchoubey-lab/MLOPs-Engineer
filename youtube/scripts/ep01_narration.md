# 🎙️ EP01 — "Layer 1: Core MLOps — The Loop That Never Ends"

**Animation file:** `animations/ep01_mlops_lifecycle.py`
**Scenes used:** `MLOpsLifecycle` → `KubernetesArchitecture`
**Target length:** 10–12 min · **Accent:** Cyan (Layer 1)

---

## COLD OPEN (⏱ ~40s — talking head or static title)
> "Most people think 'deploying a model' is the finish line. You train it, you
> push it, you're done. That mental model is exactly why so many ML systems rot
> in production. Because MLOps isn't a line — it's a *loop*. Let me show you the
> loop, and then I'll show you the engine that runs it: Kubernetes."

---

## ACT 1 — `MLOpsLifecycle` (⏱ ~4 min)

**[BEAT — title "The MLOps Lifecycle" writes on]**
> "This is the cycle every production ML system lives inside. Six stages. Watch
> them appear, and notice — they connect back to the start."

**[BEAT — "Data" node pops]**
> "It begins with **data.** Fresh, validated, versioned. Garbage in, garbage
> out is not a cliché here — it's the number-one cause of model failure."

**[BEAT — "Train" node pops]**
> "We **train.** Experiment with features, architectures, hyperparameters."

**[BEAT — "Track (MLflow)" node pops]**
> "And critically — we **track** every run with MLflow. Parameters, metrics,
> the model artifact itself, all logged to the Model Registry. If you can't
> reproduce a result, you don't have a result. You have a lucky accident."

**[BEAT — "Package (Docker)" node pops]**
> "We **package** the model into a Docker image — pinned dependencies, the
> serving code, everything it needs. The same image runs on your laptop and in
> the cluster. No more 'works on my machine.'"

**[BEAT — "Deploy (K8s+Helm)" node pops]**
> "We **deploy** onto Kubernetes, templated with Helm so the same release goes
> to staging and production with just a values change."

**[BEAT — "Monitor" node pops]**
> "And we **monitor** — latency, errors, and most importantly, *drift.* Is the
> live data still shaped like the training data?"

**[BEAT — arcs connect into a full cycle, gold packet travels the loop]**
> "Here's the part people miss. Monitoring doesn't end the process — it *feeds
> it.* When drift crosses a threshold, that signal flows right back to data and
> retraining. Watch this packet travel the whole circle. It never stops."

**[BEAT — caption: "Monitoring drift feeds back into retraining"]**
> "That's the whole game. A loop, not a line. Everything else in MLOps is just
> *tooling* for one of these six stages. Now — let's open up the most important
> tool in the deploy stage: Kubernetes."

---

## ACT 2 — `KubernetesArchitecture` (⏱ ~5 min)

**[BEAT — kicker "LAYER 1 · KUBERNETES (CKA)"]**
> "Kubernetes intimidates people because they try to memorize commands before
> they understand the shape. So let's get the shape first. A cluster has two
> halves: the brain, and the muscle."

**[BEAT — Control Plane box draws, parts reveal one by one]**
> "On the left, the **Control Plane** — the brain. The **API Server** is the
> front door; everything talks through it. The **Scheduler** decides *where*
> work runs. **etcd** is the cluster's memory — the source of truth for desired
> state. And the **Controller Manager** constantly works to make reality match
> that desired state."

**[BEAT — Worker Nodes draw on the right, with pods]**
> "On the right, the **Worker Nodes** — the muscle. This is where your
> containers actually run, grouped into **Pods.** A pod is the smallest thing
> Kubernetes deploys — usually one container, your model server."

**[BEAT — "kubectl apply" appears, arrow into API Server]**
> "Now watch a real request. You run `kubectl apply` with a YAML file. That's
> you saying: *'I want three replicas of my model running.'* It hits the **API
> Server** first — always."

**[BEAT — arrow from Control Plane to a specific pod, pod flashes green]**
> "The API Server records that desired state in etcd. The Scheduler looks at
> which nodes have room — and *places* the pod onto a worker node. The
> Controller Manager makes sure it stays running. If that pod dies at 3am,
> Kubernetes reschedules it automatically. *That's* why we use it — it's
> self-healing."

**[BEAT — caption: "API Server takes the desired state; Scheduler places pods"]**
> "So the one sentence to remember: **you declare what you want, Kubernetes
> figures out how to make it true, and keeps it true.** That's the entire
> philosophy. Declarative, not imperative."

---

## CLOSE (⏱ ~45s)
> "That loop and this cluster are Layer 1 — the foundation everything else sits
> on. Get *deep* here. Deep enough to pass the CKA, because that cert is the
> first provable checkpoint on the roadmap.
>
> Next, we jump to the layer that actually changes your salary — Layer 3, LLM
> Engineering. I'll show you how a RAG system really works and why serving large
> models efficiently is the rarest skill in this field. See you there."

---

### 🎬 Director notes
- When the gold packet travels the loop, slow your speech — let it complete a
  full revolution before you cut away. The visual *is* the point.
- For the kubectl beat, cut to a real terminal running `kubectl apply -f
  deploy.yaml` then `kubectl get pods -w` showing pods go `Pending → Running`.
  Matching the animation to reality is what makes it stick.
- If a viewer only remembers one line, make it "declare what you want,
  Kubernetes keeps it true." Say it slowly, maybe put it on screen as a callout.
