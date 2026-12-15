# AegisGraph self-explain run

## Ask

Command:
```bash
uv run python aegis.py ask "Why did AegisGraph switch from one flat dataset to separate datasets, and which Entire checkpoint shows that decision?"
```

Output:
```text
[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:520 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m 519 [0m[2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m [31m❱ [0m 520 [2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m   [2m 523 [0m[2;90m│   [0m[33m"""Internal helper for wait().[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1mfeedback_detection.py[0m:121 in                    [31m│[0m
[31m│[0m analyze_turn_for_session_context                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m118 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m119 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m120 [0m[2m│   │   [0m[94mwith[0m caller_scope([33m"[0m[33manalyze_turn_for_session_context[0m[33m"[0m):         [31m│[0m
[31m│[0m [31m❱ [0m121 [2m│   │   │   [0mresult = [94mawait[0m LLMGateway.acreate_structured_output(       [31m│[0m
[31m│[0m   [2m122 [0m[2m│   │   │   │   [0mtext_input=text_input,                                 [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   │   │   [0msystem_prompt=system_prompt,                           [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   │   │   [0mresponse_model=SessionTurnAnalysis,                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:103 in _capture_llm_call_after        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m100 [0m[2;33m│   [0m[33mfrom the call is re-raised unchanged after it is recorded.[0m         [31m│[0m
[31m│[0m   [2m101 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m102 [0m[2m│   [0m[94mif[0m [95mnot[0m capture_enabled():                                          [31m│[0m
[31m│[0m [31m❱ [0m103 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m coro[0m                                              [31m│[0m
[31m│[0m   [2m104 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m105 [0m[2m│   [0mmodel = get_llm_context_config().llm_model                         [31m│[0m
[31m│[0m   [2m106 [0m[2m│   [0mstarted_at = datetime.now(timezone.utc)                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:166 in _fail_fast_on_quota            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m163 [0m[2;33m│   [0m[33mpaths the same 402.[0m                                                [31m│[0m
[31m│[0m   [2m164 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m165 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m166 [2m│   │   [0m[94mreturn[0m [94mawait[0m coro                                              [31m│[0m
[31m│[0m   [2m167 [0m[2m│   [0m[1;4;94mexcept[0m[1;4m [0m[1;4;96mException[0m[1;4m [0m[1;4;94mas[0m[1;4m error:[0m                                         [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[1;4mraise_if_budget_exhausted(error)[0m                               [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0m[1;4mraise_if_quota_error(error)[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:67 in _record_session_usage_after     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 64 [0m[2;33m│   [0m[33many active session tracker. Failures never propagate — usage[0m       [31m│[0m
[31m│[0m   [2m 65 [0m[2;33m│   [0m[33maccounting is strictly auxiliary.[0m                                  [31m│[0m
[31m│[0m   [2m 66 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m [31m❱ [0m 67 [2m│   [0mresult = [1;4;94mawait[0m[1;4m coro[0m                                                [31m│[0m
[31m│[0m   [2m 68 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m   [2m 69 [0m[2m│   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96msession_lifecycle[0m[4;96m.[0m[4;96musage_tracking[0m[90m [0m[94mimport[0m re [31m│[0m
[31m│[0m   [2m 70 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/modules/observability/[0m[1mget_observe.py[0m:157 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m154 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96mobservability[0m[4;96m.[0m[4;96mtrace_context[0m[90m [0m[94mim[0m [31m│[0m
[31m│[0m       is_tracing_enabled                                                     [31m│[0m
[31m│[0m   [2m155 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m156 [0m[2m│   │   │   │   │   [0m[94mif[0m [95mnot[0m is_tracing_enabled():                       [31m│[0m
[31m│[0m [31m❱ [0m157 [2m│   │   │   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m wrapped(*args, **kwargs)[0m          [31m│[0m
[31m│[0m   [2m158 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m159 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mopentelemetry[0m[4;96m.[0m[4;96mtrace[0m[90m [0m[94mimport[0m SpanKind           [31m│[0m
[31m│[0m   [2m160 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:232 in async_wrapped                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m229 [0m[2m│   │   │   [0mstats.clear()                                              [31m│[0m
[31m│[0m   [2m230 [0m[2m│   │   │   [0mcopy._local.statistics = stats  [2m# noqa: SLF001[0m             [31m│[0m
[31m│[0m   [2m231 [0m[2m│   │   │   [0m[96mself[0m._local.statistics = stats                             [31m│[0m
[31m│[0m [31m❱ [0m232 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m copy(fn, *args, **kwargs)[0m  [2m# type: ignore[typ[0m [31m│[0m
[31m│[0m   [2m233 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m234 [0m[2m│   │   [0m[2m# Preserve attributes[0m                                          [31m│[0m
[31m│[0m   [2m235 [0m[2m│   │   [0masync_wrapped.retry = [96mself[0m  [2m# type: ignore[attr-defined][0m       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:126 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   [0mretry_state = RetryCallState(retry_object=[96mself[0m, fn=fn, args=ar [31m│[0m
[31m│[0m   [2m125 [0m[2m│   │   [0m[94mwhile[0m [94mTrue[0m:                                                    [31m│[0m
[31m│[0m [31m❱ [0m126 [2m│   │   │   [0mdo = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m.iter(retry_state=retry_state)[0m              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:171 in iter                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[96mself[0m._begin_iter(retry_state)                                  [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0mresult = [94mNone[0m                                                  [31m│[0m
[31m│[0m   [2m170 [0m[2m│   │   [0m[94mfor[0m action [95min[0m [96mself[0m.iter_state.actions:                         [31m│[0m
[31m│[0m [31m❱ [0m171 [2m│   │   │   [0mresult = [1;4;94mawait[0m[1;4m action(retry_state)[0m                         [31m│[0m
[31m│[0m   [2m172 [0m[2m│   │   [0m[94mreturn[0m result                                                  [31m│[0m
[31m│[0m   [2m173 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m174 [0m[2m│   [0m[1;95m@override[0m                                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m_utils.py[0m:130 in inner                                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   [0m[94mreturn[0m call                                                    [31m│[0m
[31m│[0m   [2m128 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92minner[0m(*args: typing.Any, **kwargs: typing.Any) -> typing [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   [0m[94mreturn[0m [1;4mcall(*args, **kwargs)[0m                                   [31m│[0m
[31m│[0m   [2m131 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m132 [0m[2m│   [0m[94mreturn[0m inner                                                       [31m│[0m
[31m│[0m   [2m133 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m__init__.py[0m:462 in <lambda>                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m459 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m460 [0m[2m│   [0m[94mdef[0m[90m [0m[92m_post_retry_check_actions[0m([96mself[0m, retry_state: [33m"[0m[33mRetryCallState[0m[33m"[0m) [31m│[0m
[31m│[0m   [2m461 [0m[2m│   │   [0m[94mif[0m [95mnot[0m ([96mself[0m.iter_state.is_explicit_retry [95mor[0m [96mself[0m.iter_state.r [31m│[0m
[31m│[0m [31m❱ [0m462 [2m│   │   │   [0m[96mself[0m._add_action_func([94mlambda[0m rs: [1;4mrs.outcome.result()[0m)      [31m│[0m
[31m│[0m   [2m463 [0m[2m│   │   │   [0m[94mreturn[0m                                                     [31m│[0m
[31m│[0m   [2m464 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m465 [0m[2m│   │   [0m[94mif[0m [96mself[0m.after [95mis[0m [95mnot[0m [94mNone[0m:                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:449 in result                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   │   [0m[94mif[0m [96mself[0m._state [95min[0m [CANCELLED, CANCELLED_AND_NOTIFIED]: [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   │   │   [0m[94mraise[0m CancelledError()                             [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   │   [0m[94melif[0m [96mself[0m._state == FINISHED:                          [31m│[0m
[31m│[0m [31m❱ [0m449 [2m│   │   │   │   │   [0m[94mreturn[0m [96mself[0m.__get_result()                         [31m│[0m
[31m│[0m   [2m450 [0m[2m│   │   │   │   [0m                                                       [31m│[0m
[31m│[0m   [2m451 [0m[2m│   │   │   │   [0m[96mself[0m._condition.wait(timeout)                          [31m│[0m
[31m│[0m   [2m452 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:401 in __get_result          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m398 [0m[2m│   [0m[94mdef[0m[90m [0m[92m__get_result[0m([96mself[0m):                                            [31m│[0m
[31m│[0m   [2m399 [0m[2m│   │   [0m[94mif[0m [96mself[0m._exception:                                            [31m│[0m
[31m│[0m   [2m400 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m401 [2m│   │   │   │   [0m[94mraise[0m [96mself[0m._exception                                  [31m│[0m
[31m│[0m   [2m402 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m403 [0m[2m│   │   │   │   [0m[2m# Break a reference cycle with the exception in self._[0m [31m│[0m
[31m│[0m   [2m404 [0m[2m│   │   │   │   [0m[1;4;96mself[0m = [94mNone[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:130 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   │   │   │   │   [0mresult = [94mawait[0m fn(*args, **kwargs)             [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   │   │   │   [0m[94melse[0m:                                              [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   │   │   │   │   [0mresult = fn(*args, **kwargs)                   [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:547 in acreate_structured_output                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m544 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m545 [0m[2m│   │   [0mstructured_model = cast([96mtype[0m[BaseModel], response_model)       [31m│[0m
[31m│[0m   [2m546 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m [31m❱ [0m547 [2m│   │   │   [0mresult = [94mawait[0m [96mself[0m._acreate_structured(                   [31m│[0m
[31m│[0m   [2m548 [0m[2m│   │   │   │   [0mtext_input,                                            [31m│[0m
[31m│[0m   [2m549 [0m[2m│   │   │   │   [0msystem_prompt,                                         [31m│[0m
[31m│[0m   [2m550 [0m[2m│   │   │   │   [0mstructured_model,                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:485 in _acreate_structured                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m482 [0m[2m│   │   │   │   │   │   │   [0mresponse_model.[91m__name__[0m,                   [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   │   │   [0merror,                                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   │   [0m)                                              [31m│[0m
[31m│[0m [31m❱ [0m485 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._acreate_json_fallback([0m                      [31m│[0m
[31m│[0m   [2m486 [0m[2m│   │   │   [0m[1;4mtext_input,[0m                                                [31m│[0m
[31m│[0m   [2m487 [0m[2m│   │   │   [0m[1;4msystem_prompt,[0m                                             [31m│[0m
[31m│[0m   [2m488 [0m[2m│   │   │   [0m[1;4mresponse_model,[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:379 in _acreate_json_fallback                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m376 [0m[2m│   │   │   │   [0m)                                                      [31m│[0m
[31m│[0m   [2m377 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m378 [0m[2m│   │   │   [0m[94masync[0m [94mwith[0m llm_rate_limiter_context_manager():             [31m│[0m
[31m│[0m [31m❱ [0m379 [2m│   │   │   │   [0mresponse = [1;4;94mawait[0m[1;4m litellm.acompletion([0m                  [31m│[0m
[31m│[0m   [2m380 [0m[2m│   │   │   │   │   [0m[1;4mmodel=model,[0m                                       [31m│[0m
[31m│[0m   [2m381 [0m[2m│   │   │   │   │   [0m[1;4mmessages=[[0m                                         [31m│[0m
[31m│[0m   [2m382 [0m[2m│   │   │   │   │   │   [0m[1;4m{[0m[1;4;33m"[0m[1;4;33mrole[0m[1;4;33m"[0m[1;4m: [0m[1;4;33m"[0m[1;4;33msystem[0m[1;4;33m"[0m[1;4m, [0m[1;4;33m"[0m[1;4;33mcontent[0m[1;4;33m"[0m[1;4m: augmented_system[0m [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/chat_completions/[0m[1mdispatch.py[0m:130 in acompletion                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m                                                                       [31m│[0m
[31m│[0m   [2m128 [0m[94masync[0m [94mdef[0m[90m [0m[92macompletion[0m(*args: [96mobject[0m, **kwargs: [96mobject[0m) -> ChatResult:  [31m│[0m
[31m│[0m       [2mpreserve the public call shape[0m                                         [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0mpython: Final = _PYTHON_ACOMPLETION                                [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m _ADISPATCH.arun([0m                                      [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   [0m[1;4margs,[0m                                                          [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   [0m[1;4m_FLAG.dropped(kwargs),[0m                                         [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   [0m[1;4mpython=python,[0m                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/rust_bridge/[0m[1mdispatch.py[0m:108 in arun                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m105 [0m[2m│   │   │   │   [0mrules=selected_rules,                                  [31m│[0m
[31m│[0m   [2m106 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m107 [0m[2m│   │   [0m[94mif[0m [95mnot[0m catalog.rust_might_handle([96mself[0m.route, selected_rules):  [31m│[0m
[31m│[0m [31m❱ [0m108 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m python(*args, **kwargs)[0m                       [31m│[0m
[31m│[0m   [2m109 [0m[2m│   │   [0mrequest: Final = [96mself[0m.request(args, kwargs)                    [31m│[0m
[31m│[0m   [2m110 [0m[2m│   │   [0m[94mif[0m request [95mis[0m [94mNone[0m:                                            [31m│[0m
[31m│[0m   [2m111 [0m[2m│   │   │   [0m[94mreturn[0m [94mawait[0m python(*args, **kwargs)                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mutils.py[0m:2891 in wrapper_async                                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 2888 [0m[2m│   │   │   │   [0m[94melse[0m kwargs                                          [31m│[0m
[31m│[0m   [2m 2889 [0m[2m│   │   │   [0m)                                                        [31m│[0m
[31m│[0m   [2m 2890 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 2891 [2m│   │   │   │   [0mresult = [94mawait[0m original_function(*args, **call_kwarg [31m│[0m
[31m│[0m   [2m 2892 [0m[2m│   │   │   [0m[94mexcept[0m [96mException[0m [94mas[0m deployment_error:                    [31m│[0m
[31m│[0m   [2m 2893 [0m[2m│   │   │   │   [0m_deployment_call_end_time = datetime.datetime.now()  [31m│[0m
[31m│[0m         [2mmatches the naive datetimes this whole function already times start_[0m [31m│[0m
[31m│[0m   [2m 2894 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1044 in acompletion                                           [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1041 [0m[2m│   │   │   │   [0mresponse = _model_response_from_cached_dict(init_res [31m│[0m
[31m│[0m   [2m 1042 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1043 [0m[2m│   │   [0m[94melif[0m asyncio.iscoroutine(init_response):                     [31m│[0m
[31m│[0m [31m❱ [0m 1044 [2m│   │   │   [0mresponse = [94mawait[0m _resolve_dispatched_chat_response(init_ [31m│[0m
[31m│[0m   [2m 1045 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1046 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1047 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1114 in _resolve_dispatched_chat_response                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1111 [0m[94masync[0m [94mdef[0m[90m [0m[92m_resolve_dispatched_chat_response[0m(                         [31m│[0m
[31m│[0m   [2m 1112 [0m[2m│   [0mpending: Coroutine[[96mobject[0m, [96mobject[0m, ModelResponse | CustomStreamW [31m│[0m
[31m│[0m   [2m 1113 [0m) -> ModelResponse | CustomStreamWrapper:                            [31m│[0m
[31m│[0m [31m❱ [0m 1114 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m pending[0m                                             [31m│[0m
[31m│[0m   [2m 1115 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1116 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1117 [0m[94mdef[0m[90m [0m[92m_model_response_from_cached_dict[0m(cached_response_dict: Mapping[[96ms[0m [31m│[0m
[31m│[0m         ModelResponse:                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1356 in transform_then_dispatch [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1353 [0m[2m│   │   │   │   │   [0m[94mif[0m [96misinstance[0m(provider_config, SignsRequestsWith [31m│[0m
[31m│[0m   [2m 1354 [0m[2m│   │   │   │   │   [0m[94melse[0m asyncio.to_thread(sign_and_log, transformed [31m│[0m
[31m│[0m   [2m 1355 [0m[2m│   │   │   │   [0m)                                                    [31m│[0m
[31m│[0m [31m❱ [0m 1356 [2m│   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m dispatch_async(*signed_request)[0m         [31m│[0m
[31m│[0m   [2m 1357 [0m[2m│   │   │   [0m                                                         [31m│[0m
[31m│[0m   [2m 1358 [0m[2m│   │   │   [0m[94mreturn[0m transform_then_dispatch()                         [31m│[0m
[31m│[0m   [2m 1359 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1148 in async_completion        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1145 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1146 [0m[2m│   │   │   [0masync_httpx_client = client                              [31m│[0m
[31m│[0m   [2m 1147 [0m[2m│   │   [0m                                                             [31m│[0m
[31m│[0m [31m❱ [0m 1148 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._make_common_async_call([0m        [31m│[0m
[31m│[0m   [2m 1149 [0m[2m│   │   │   [0m[1;4masync_httpx_client=async_httpx_client,[0m                   [31m│[0m
[31m│[0m   [2m 1150 [0m[2m│   │   │   [0m[1;4mprovider_config=provider_config,[0m                         [31m│[0m
[31m│[0m   [2m 1151 [0m[2m│   │   │   [0m[1;4mapi_base=api_base,[0m                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1034 in _make_common_async_call [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1031 [0m[2m│   │   [0mresponse: httpx.Response | [94mNone[0m = [94mNone[0m                       [31m│[0m
[31m│[0m   [2m 1032 [0m[2m│   │   [0m[94mfor[0m i [95min[0m [96mrange[0m([96mmax[0m(max_retry_on_unprocessable_entity_error,  [31m│[0m
[31m│[0m   [2m 1033 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 1034 [2m│   │   │   │   [0mresponse = [94mawait[0m async_httpx_client.post(            [31m│[0m
[31m│[0m   [2m 1035 [0m[2m│   │   │   │   │   [0murl=api_base,                                    [31m│[0m
[31m│[0m   [2m 1036 [0m[2m│   │   │   │   │   [0mheaders=headers,                                 [31m│[0m
[31m│[0m   [2m 1037 [0m[2m│   │   │   │   │   [0mdata=(signed_json_body [94mif[0m signed_json_body [95mis[0m [95mno[0m [31m│[0m
[31m│[0m         json.dumps(data)),                                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/litellm_core_utils/[0m[1mlogging_utils.py[0m:414 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m411 [0m[2m│   │   │   [0mparent_otel_span: Final =                                  [31m│[0m
[31m│[0m       _get_parent_otel_span_from_logging_obj(logging_obj)                    [31m│[0m
[31m│[0m   [2m412 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m413 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m414 [2m│   │   │   │   [0mresult: Final = [94mawait[0m func(*args, **kwargs)            [31m│[0m
[31m│[0m   [2m415 [0m[2m│   │   │   │   [0m[94mreturn[0m result                                          [31m│[0m
[31m│[0m   [2m416 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m417 [0m[2m│   │   │   │   [0mend_time: Final = datetime.now()                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mhttp_handler.py[0m:1093 in post                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1090 [0m[2m│   │   │   │   [0mfiles=files,                                          [31m│[0m
[31m│[0m   [2m1091 [0m[2m│   │   │   │   [0mcontent=request_content,                              [31m│[0m
[31m│[0m   [2m1092 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m [31m❱ [0m1093 [2m│   │   │   [0mresponse: Final = [94mawait[0m [96mself[0m.client.send(req, stream=stre [31m│[0m
[31m│[0m   [2m1094 [0m[2m│   │   │   [0m[94mif[0m stream:                                                [31m│[0m
[31m│[0m   [2m1095 [0m[2m│   │   │   │   [0manchor_handler_to(response, [96mself[0m)                     [31m│[0m
[31m│[0m   [2m1096 [0m[2m│   │   │   [0mresponse.raise_for_status()                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1629 in send                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1626 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1627 [0m[2m│   │   [0mauth = [96mself[0m._build_request_auth(request, auth)                [31m│[0m
[31m│[0m   [2m1628 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m [31m❱ [0m1629 [2m│   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_handling_auth([0m                    [31m│[0m
[31m│[0m   [2m1630 [0m[2m│   │   │   [0m[1;4mrequest,[0m                                                  [31m│[0m
[31m│[0m   [2m1631 [0m[2m│   │   │   [0m[1;4mauth=auth,[0m                                                [31m│[0m
[31m│[0m   [2m1632 [0m[2m│   │   │   [0m[1;4mfollow_redirects=follow_redirects,[0m                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1657 in _send_handling_auth                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1654 [0m[2m│   │   │   [0mrequest = [94mawait[0m auth_flow.[92m__anext__[0m()                     [31m│[0m
[31m│[0m   [2m1655 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m   [2m1656 [0m[2m│   │   │   [0m[94mwhile[0m [94mTrue[0m:                                               [31m│[0m
[31m│[0m [31m❱ [0m1657 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._send_handling_redirects(       [31m│[0m
[31m│[0m   [2m1658 [0m[2m│   │   │   │   │   [0mrequest,                                          [31m│[0m
[31m│[0m   [2m1659 [0m[2m│   │   │   │   │   [0mfollow_redirects=follow_redirects,                [31m│[0m
[31m│[0m   [2m1660 [0m[2m│   │   │   │   │   [0mhistory=history,                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1694 in _send_handling_redirects                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1691 [0m[2m│   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mrequest[0m[33m"[0m]:                 [31m│[0m
[31m│[0m   [2m1692 [0m[2m│   │   │   │   [0m[94mawait[0m hook(request)                                   [31m│[0m
[31m│[0m   [2m1693 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m [31m❱ [0m1694 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_single_request(request)[0m       [31m│[0m
[31m│[0m   [2m1695 [0m[2m│   │   │   [0m[94mtry[0m:                                                      [31m│[0m
[31m│[0m   [2m1696 [0m[2m│   │   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mresponse[0m[33m"[0m]:            [31m│[0m
[31m│[0m   [2m1697 [0m[2m│   │   │   │   │   [0m[94mawait[0m hook(response)                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1730 in _send_single_request                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1727 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m   [2m1728 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1729 [0m[2m│   │   [0m[94mwith[0m request_context(request=request):                        [31m│[0m
[31m│[0m [31m❱ [0m1730 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m transport.handle_async_request(request)[0m  [31m│[0m
[31m│[0m   [2m1731 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1732 [0m[2m│   │   [0m[94massert[0m [96misinstance[0m(response.stream, AsyncByteStream)           [31m│[0m
[31m│[0m   [2m1733 [0m[2m│   │   [0mresponse.request = request                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:482 in handle_async_request    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m479 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m480 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m   [2m481 [0m[2m│   │   │   [0m[94mwith[0m map_aiohttp_exceptions():                             [31m│[0m
[31m│[0m [31m❱ [0m482 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._make_aiohttp_request(           [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   [0mclient_session=client_session,                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   [0mrequest=request,                                   [31m│[0m
[31m│[0m   [2m485 [0m[2m│   │   │   │   │   [0mtimeout=timeout,                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:445 in _make_aiohttp_request   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m442 [0m[2m│   │   [0m[2m# not a valid value for aiohttp's ssl parameter).[0m              [31m│[0m
[31m│[0m   [2m443 [0m[2m│   │   [0mssl_option: Final[AiohttpSslRequestOption] = _NO_SSL_OVERRIDE  [31m│[0m
[31m│[0m       [94mNone[0m [94melse[0m {[33m"[0m[33mssl[0m[33m"[0m: ssl_verify}                                          [31m│[0m
[31m│[0m   [2m444 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m [31m❱ [0m445 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m client_session.request([0m                [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   [0m[1;4mmethod=request.method,[0m                                     [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   [0m[1;4murl=YarlURL([0m[1;4;96mstr[0m[1;4m(request.url), encoded=[0m[1;4;94mTrue[0m[1;4m),[0m               [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   [0m[1;4mheaders=request.headers,[0m                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:1756 in __aenter__                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1753 [0m[2m│   │   [0m[94mreturn[0m [96mself[0m.[92m__await__[0m()                                       [31m│[0m
[31m│[0m   [2m1754 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1755 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aenter__[0m([96mself[0m) -> _RetType_co:                        [31m│[0m
[31m│[0m [31m❱ [0m1756 [2m│   │   [0m[96mself[0m._resp: _RetType_co = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._coro[0m                    [31m│[0m
[31m│[0m   [2m1757 [0m[2m│   │   [0m[94mreturn[0m [94mawait[0m [96mself[0m._resp.[92m__aenter__[0m()  [2m# type: ignore[return-v[0m [31m│[0m
[31m│[0m   [2m1758 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1759 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aexit__[0m(                                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:900 in _request                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 897 [0m[2m│   │   │   │   │   │   [0mhandler = _connect_and_send_request           [31m│[0m
[31m│[0m   [2m 898 [0m[2m│   │   │   │   │   [0m                                                  [31m│[0m
[31m│[0m   [2m 899 [0m[2m│   │   │   │   │   [0m[94mtry[0m:                                              [31m│[0m
[31m│[0m [31m❱ [0m 900 [2m│   │   │   │   │   │   [0mresp = [94mawait[0m handler(req)                     [31m│[0m
[31m│[0m   [2m 901 [0m[2m│   │   │   │   │   [0m[2m# Client connector errors should not be retried[0m   [31m│[0m
[31m│[0m   [2m 902 [0m[2m│   │   │   │   │   [0m[94mexcept[0m (                                          [31m│[0m
[31m│[0m   [2m 903 [0m[2m│   │   │   │   │   │   [0mConnectionTimeoutError,                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:878 in _connect_and_send_request                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 875 [0m[2m│   │   │   │   │   │   [0m[94mtry[0m:                                          [31m│[0m
[31m│[0m   [2m 876 [0m[2m│   │   │   │   │   │   │   [0mresp = [94mawait[0m req.send(conn)               [31m│[0m
[31m│[0m   [2m 877 [0m[2m│   │   │   │   │   │   │   [0m[94mtry[0m:                                      [31m│[0m
[31m│[0m [31m❱ [0m 878 [2m│   │   │   │   │   │   │   │   [0m[94mawait[0m resp.start(conn)                [31m│[0m
[31m│[0m   [2m 879 [0m[2m│   │   │   │   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                     [31m│[0m
[31m│[0m   [2m 880 [0m[2m│   │   │   │   │   │   │   │   [0mresp.close()                          [31m│[0m
[31m│[0m   [2m 881 [0m[2m│   │   │   │   │   │   │   │   [0m[94mraise[0m                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient_reqrep.py[0m:745 in start                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 742 [0m[2m│   │   │   │   [0m[2m# read response[0m                                       [31m│[0m
[31m│[0m   [2m 743 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                  [31m│[0m
[31m│[0m   [2m 744 [0m[2m│   │   │   │   │   [0mprotocol = [96mself[0m._protocol                         [31m│[0m
[31m│[0m [31m❱ [0m 745 [2m│   │   │   │   │   [0mmessage, payload = [94mawait[0m protocol.read()  [2m# type:[0m [31m│[0m
[31m│[0m   [2m 746 [0m[2m│   │   │   │   [0m[1;4;94mexcept[0m[1;4m http.HttpProcessingError [0m[1;4;94mas[0m[1;4m exc:[0m               [31m│[0m
[31m│[0m   [2m 747 [0m[2m│   │   │   │   │   [0m[1;4;94mraise[0m[1;4m ClientResponseError([0m                        [31m│[0m
[31m│[0m   [2m 748 [0m[2m│   │   │   │   │   │   [0m[1;4;96mself[0m[1;4m.request_info,[0m                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mstreams.py[0m:716 in read                                                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m713 [0m[2m│   │   │   [0m[94massert[0m [95mnot[0m [96mself[0m._waiter                                    [31m│[0m
[31m│[0m   [2m714 [0m[2m│   │   │   [0m[96mself[0m._waiter = [96mself[0m._loop.create_future()                  [31m│[0m
[31m│[0m   [2m715 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m716 [2m│   │   │   │   [0m[94mawait[0m [96mself[0m._waiter                                     [31m│[0m
[31m│[0m   [2m717 [0m[2m│   │   │   [0m[94mexcept[0m (asyncio.CancelledError, asyncio.TimeoutError):     [31m│[0m
[31m│[0m   [2m718 [0m[2m│   │   │   │   [0m[96mself[0m._waiter = [94mNone[0m                                    [31m│[0m
[31m│[0m   [2m719 [0m[2m│   │   │   │   [0m[1;4;94mraise[0m                                                  [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mCancelledError[0m

[3mThe above exception was the direct cause of the following exception:[0m

[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1msession_concurrent_turn.py[0m:182 in analyze_turn  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m179 [0m[2;33m│   [0m[33mto keep the generated answer or store an acknowledgement instead.[0m  [31m│[0m
[31m│[0m   [2m180 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m181 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m182 [2m│   │   [0m[94mreturn[0m [94mawait[0m asyncio.wait_for(                                 [31m│[0m
[31m│[0m   [2m183 [0m[2m│   │   │   [0manalyze_turn_for_session_context(                          [31m│[0m
[31m│[0m   [2m184 [0m[2m│   │   │   │   [0msnapshot.raw_message,                                  [31m│[0m
[31m│[0m   [2m185 [0m[2m│   │   │   │   [0mprevious_question=snapshot.previous_question,          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:519 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 516 [0m[2m│   │   [0m[94mexcept[0m exceptions.CancelledError [94mas[0m exc:                      [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m [31m❱ [0m 519 [2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m   [2m 520 [0m[2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtimeouts.py[0m:115 in __aexit__                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m112 [0m[2m│   │   │   [0m[94mif[0m [96mself[0m._task.uncancel() <= [96mself[0m._cancelling [95mand[0m exc_type  [31m│[0m
[31m│[0m       exceptions.CancelledError:                                             [31m│[0m
[31m│[0m   [2m113 [0m[2m│   │   │   │   [0m[2m# Since there are no new cancel requests, we're[0m        [31m│[0m
[31m│[0m   [2m114 [0m[2m│   │   │   │   [0m[2m# handling this.[0m                                       [31m│[0m
[31m│[0m [31m❱ [0m115 [2m│   │   │   │   [0m[1;4;94mraise[0m[1;4m [0m[1;4;96mTimeoutError[0m[1;4m [0m[1;4;94mfrom[0m[1;4;90m [0m[1;4;96mexc_val[0m                        [31m│[0m
[31m│[0m   [2m116 [0m[2m│   │   [0m[94melif[0m [96mself[0m._state [95mis[0m _State.ENTERED:                            [31m│[0m
[31m│[0m   [2m117 [0m[2m│   │   │   [0m[96mself[0m._state = _State.EXITED                                [31m│[0m
[31m│[0m   [2m118 [0m                                                                       [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mTimeoutError[0m


[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:520 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m 519 [0m[2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m [31m❱ [0m 520 [2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m   [2m 523 [0m[2;90m│   [0m[33m"""Internal helper for wait().[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1mfeedback_detection.py[0m:121 in                    [31m│[0m
[31m│[0m analyze_turn_for_session_context                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m118 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m119 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m120 [0m[2m│   │   [0m[94mwith[0m caller_scope([33m"[0m[33manalyze_turn_for_session_context[0m[33m"[0m):         [31m│[0m
[31m│[0m [31m❱ [0m121 [2m│   │   │   [0mresult = [94mawait[0m LLMGateway.acreate_structured_output(       [31m│[0m
[31m│[0m   [2m122 [0m[2m│   │   │   │   [0mtext_input=text_input,                                 [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   │   │   [0msystem_prompt=system_prompt,                           [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   │   │   [0mresponse_model=SessionTurnAnalysis,                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:103 in _capture_llm_call_after        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m100 [0m[2;33m│   [0m[33mfrom the call is re-raised unchanged after it is recorded.[0m         [31m│[0m
[31m│[0m   [2m101 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m102 [0m[2m│   [0m[94mif[0m [95mnot[0m capture_enabled():                                          [31m│[0m
[31m│[0m [31m❱ [0m103 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m coro[0m                                              [31m│[0m
[31m│[0m   [2m104 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m105 [0m[2m│   [0mmodel = get_llm_context_config().llm_model                         [31m│[0m
[31m│[0m   [2m106 [0m[2m│   [0mstarted_at = datetime.now(timezone.utc)                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:166 in _fail_fast_on_quota            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m163 [0m[2;33m│   [0m[33mpaths the same 402.[0m                                                [31m│[0m
[31m│[0m   [2m164 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m165 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m166 [2m│   │   [0m[94mreturn[0m [94mawait[0m coro                                              [31m│[0m
[31m│[0m   [2m167 [0m[2m│   [0m[1;4;94mexcept[0m[1;4m [0m[1;4;96mException[0m[1;4m [0m[1;4;94mas[0m[1;4m error:[0m                                         [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[1;4mraise_if_budget_exhausted(error)[0m                               [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0m[1;4mraise_if_quota_error(error)[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:67 in _record_session_usage_after     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 64 [0m[2;33m│   [0m[33many active session tracker. Failures never propagate — usage[0m       [31m│[0m
[31m│[0m   [2m 65 [0m[2;33m│   [0m[33maccounting is strictly auxiliary.[0m                                  [31m│[0m
[31m│[0m   [2m 66 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m [31m❱ [0m 67 [2m│   [0mresult = [1;4;94mawait[0m[1;4m coro[0m                                                [31m│[0m
[31m│[0m   [2m 68 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m   [2m 69 [0m[2m│   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96msession_lifecycle[0m[4;96m.[0m[4;96musage_tracking[0m[90m [0m[94mimport[0m re [31m│[0m
[31m│[0m   [2m 70 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/modules/observability/[0m[1mget_observe.py[0m:157 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m154 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96mobservability[0m[4;96m.[0m[4;96mtrace_context[0m[90m [0m[94mim[0m [31m│[0m
[31m│[0m       is_tracing_enabled                                                     [31m│[0m
[31m│[0m   [2m155 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m156 [0m[2m│   │   │   │   │   [0m[94mif[0m [95mnot[0m is_tracing_enabled():                       [31m│[0m
[31m│[0m [31m❱ [0m157 [2m│   │   │   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m wrapped(*args, **kwargs)[0m          [31m│[0m
[31m│[0m   [2m158 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m159 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mopentelemetry[0m[4;96m.[0m[4;96mtrace[0m[90m [0m[94mimport[0m SpanKind           [31m│[0m
[31m│[0m   [2m160 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:232 in async_wrapped                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m229 [0m[2m│   │   │   [0mstats.clear()                                              [31m│[0m
[31m│[0m   [2m230 [0m[2m│   │   │   [0mcopy._local.statistics = stats  [2m# noqa: SLF001[0m             [31m│[0m
[31m│[0m   [2m231 [0m[2m│   │   │   [0m[96mself[0m._local.statistics = stats                             [31m│[0m
[31m│[0m [31m❱ [0m232 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m copy(fn, *args, **kwargs)[0m  [2m# type: ignore[typ[0m [31m│[0m
[31m│[0m   [2m233 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m234 [0m[2m│   │   [0m[2m# Preserve attributes[0m                                          [31m│[0m
[31m│[0m   [2m235 [0m[2m│   │   [0masync_wrapped.retry = [96mself[0m  [2m# type: ignore[attr-defined][0m       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:126 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   [0mretry_state = RetryCallState(retry_object=[96mself[0m, fn=fn, args=ar [31m│[0m
[31m│[0m   [2m125 [0m[2m│   │   [0m[94mwhile[0m [94mTrue[0m:                                                    [31m│[0m
[31m│[0m [31m❱ [0m126 [2m│   │   │   [0mdo = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m.iter(retry_state=retry_state)[0m              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:171 in iter                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[96mself[0m._begin_iter(retry_state)                                  [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0mresult = [94mNone[0m                                                  [31m│[0m
[31m│[0m   [2m170 [0m[2m│   │   [0m[94mfor[0m action [95min[0m [96mself[0m.iter_state.actions:                         [31m│[0m
[31m│[0m [31m❱ [0m171 [2m│   │   │   [0mresult = [1;4;94mawait[0m[1;4m action(retry_state)[0m                         [31m│[0m
[31m│[0m   [2m172 [0m[2m│   │   [0m[94mreturn[0m result                                                  [31m│[0m
[31m│[0m   [2m173 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m174 [0m[2m│   [0m[1;95m@override[0m                                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m_utils.py[0m:130 in inner                                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   [0m[94mreturn[0m call                                                    [31m│[0m
[31m│[0m   [2m128 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92minner[0m(*args: typing.Any, **kwargs: typing.Any) -> typing [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   [0m[94mreturn[0m [1;4mcall(*args, **kwargs)[0m                                   [31m│[0m
[31m│[0m   [2m131 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m132 [0m[2m│   [0m[94mreturn[0m inner                                                       [31m│[0m
[31m│[0m   [2m133 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m__init__.py[0m:462 in <lambda>                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m459 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m460 [0m[2m│   [0m[94mdef[0m[90m [0m[92m_post_retry_check_actions[0m([96mself[0m, retry_state: [33m"[0m[33mRetryCallState[0m[33m"[0m) [31m│[0m
[31m│[0m   [2m461 [0m[2m│   │   [0m[94mif[0m [95mnot[0m ([96mself[0m.iter_state.is_explicit_retry [95mor[0m [96mself[0m.iter_state.r [31m│[0m
[31m│[0m [31m❱ [0m462 [2m│   │   │   [0m[96mself[0m._add_action_func([94mlambda[0m rs: [1;4mrs.outcome.result()[0m)      [31m│[0m
[31m│[0m   [2m463 [0m[2m│   │   │   [0m[94mreturn[0m                                                     [31m│[0m
[31m│[0m   [2m464 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m465 [0m[2m│   │   [0m[94mif[0m [96mself[0m.after [95mis[0m [95mnot[0m [94mNone[0m:                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:449 in result                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   │   [0m[94mif[0m [96mself[0m._state [95min[0m [CANCELLED, CANCELLED_AND_NOTIFIED]: [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   │   │   [0m[94mraise[0m CancelledError()                             [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   │   [0m[94melif[0m [96mself[0m._state == FINISHED:                          [31m│[0m
[31m│[0m [31m❱ [0m449 [2m│   │   │   │   │   [0m[94mreturn[0m [96mself[0m.__get_result()                         [31m│[0m
[31m│[0m   [2m450 [0m[2m│   │   │   │   [0m                                                       [31m│[0m
[31m│[0m   [2m451 [0m[2m│   │   │   │   [0m[96mself[0m._condition.wait(timeout)                          [31m│[0m
[31m│[0m   [2m452 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:401 in __get_result          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m398 [0m[2m│   [0m[94mdef[0m[90m [0m[92m__get_result[0m([96mself[0m):                                            [31m│[0m
[31m│[0m   [2m399 [0m[2m│   │   [0m[94mif[0m [96mself[0m._exception:                                            [31m│[0m
[31m│[0m   [2m400 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m401 [2m│   │   │   │   [0m[94mraise[0m [96mself[0m._exception                                  [31m│[0m
[31m│[0m   [2m402 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m403 [0m[2m│   │   │   │   [0m[2m# Break a reference cycle with the exception in self._[0m [31m│[0m
[31m│[0m   [2m404 [0m[2m│   │   │   │   [0m[1;4;96mself[0m = [94mNone[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:130 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   │   │   │   │   [0mresult = [94mawait[0m fn(*args, **kwargs)             [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   │   │   │   [0m[94melse[0m:                                              [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   │   │   │   │   [0mresult = fn(*args, **kwargs)                   [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:547 in acreate_structured_output                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m544 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m545 [0m[2m│   │   [0mstructured_model = cast([96mtype[0m[BaseModel], response_model)       [31m│[0m
[31m│[0m   [2m546 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m [31m❱ [0m547 [2m│   │   │   [0mresult = [94mawait[0m [96mself[0m._acreate_structured(                   [31m│[0m
[31m│[0m   [2m548 [0m[2m│   │   │   │   [0mtext_input,                                            [31m│[0m
[31m│[0m   [2m549 [0m[2m│   │   │   │   [0msystem_prompt,                                         [31m│[0m
[31m│[0m   [2m550 [0m[2m│   │   │   │   [0mstructured_model,                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:485 in _acreate_structured                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m482 [0m[2m│   │   │   │   │   │   │   [0mresponse_model.[91m__name__[0m,                   [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   │   │   [0merror,                                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   │   [0m)                                              [31m│[0m
[31m│[0m [31m❱ [0m485 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._acreate_json_fallback([0m                      [31m│[0m
[31m│[0m   [2m486 [0m[2m│   │   │   [0m[1;4mtext_input,[0m                                                [31m│[0m
[31m│[0m   [2m487 [0m[2m│   │   │   [0m[1;4msystem_prompt,[0m                                             [31m│[0m
[31m│[0m   [2m488 [0m[2m│   │   │   [0m[1;4mresponse_model,[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:379 in _acreate_json_fallback                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m376 [0m[2m│   │   │   │   [0m)                                                      [31m│[0m
[31m│[0m   [2m377 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m378 [0m[2m│   │   │   [0m[94masync[0m [94mwith[0m llm_rate_limiter_context_manager():             [31m│[0m
[31m│[0m [31m❱ [0m379 [2m│   │   │   │   [0mresponse = [1;4;94mawait[0m[1;4m litellm.acompletion([0m                  [31m│[0m
[31m│[0m   [2m380 [0m[2m│   │   │   │   │   [0m[1;4mmodel=model,[0m                                       [31m│[0m
[31m│[0m   [2m381 [0m[2m│   │   │   │   │   [0m[1;4mmessages=[[0m                                         [31m│[0m
[31m│[0m   [2m382 [0m[2m│   │   │   │   │   │   [0m[1;4m{[0m[1;4;33m"[0m[1;4;33mrole[0m[1;4;33m"[0m[1;4m: [0m[1;4;33m"[0m[1;4;33msystem[0m[1;4;33m"[0m[1;4m, [0m[1;4;33m"[0m[1;4;33mcontent[0m[1;4;33m"[0m[1;4m: augmented_system[0m [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/chat_completions/[0m[1mdispatch.py[0m:130 in acompletion                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m                                                                       [31m│[0m
[31m│[0m   [2m128 [0m[94masync[0m [94mdef[0m[90m [0m[92macompletion[0m(*args: [96mobject[0m, **kwargs: [96mobject[0m) -> ChatResult:  [31m│[0m
[31m│[0m       [2mpreserve the public call shape[0m                                         [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0mpython: Final = _PYTHON_ACOMPLETION                                [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m _ADISPATCH.arun([0m                                      [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   [0m[1;4margs,[0m                                                          [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   [0m[1;4m_FLAG.dropped(kwargs),[0m                                         [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   [0m[1;4mpython=python,[0m                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/rust_bridge/[0m[1mdispatch.py[0m:108 in arun                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m105 [0m[2m│   │   │   │   [0mrules=selected_rules,                                  [31m│[0m
[31m│[0m   [2m106 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m107 [0m[2m│   │   [0m[94mif[0m [95mnot[0m catalog.rust_might_handle([96mself[0m.route, selected_rules):  [31m│[0m
[31m│[0m [31m❱ [0m108 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m python(*args, **kwargs)[0m                       [31m│[0m
[31m│[0m   [2m109 [0m[2m│   │   [0mrequest: Final = [96mself[0m.request(args, kwargs)                    [31m│[0m
[31m│[0m   [2m110 [0m[2m│   │   [0m[94mif[0m request [95mis[0m [94mNone[0m:                                            [31m│[0m
[31m│[0m   [2m111 [0m[2m│   │   │   [0m[94mreturn[0m [94mawait[0m python(*args, **kwargs)                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mutils.py[0m:2891 in wrapper_async                                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 2888 [0m[2m│   │   │   │   [0m[94melse[0m kwargs                                          [31m│[0m
[31m│[0m   [2m 2889 [0m[2m│   │   │   [0m)                                                        [31m│[0m
[31m│[0m   [2m 2890 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 2891 [2m│   │   │   │   [0mresult = [94mawait[0m original_function(*args, **call_kwarg [31m│[0m
[31m│[0m   [2m 2892 [0m[2m│   │   │   [0m[94mexcept[0m [96mException[0m [94mas[0m deployment_error:                    [31m│[0m
[31m│[0m   [2m 2893 [0m[2m│   │   │   │   [0m_deployment_call_end_time = datetime.datetime.now()  [31m│[0m
[31m│[0m         [2mmatches the naive datetimes this whole function already times start_[0m [31m│[0m
[31m│[0m   [2m 2894 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1044 in acompletion                                           [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1041 [0m[2m│   │   │   │   [0mresponse = _model_response_from_cached_dict(init_res [31m│[0m
[31m│[0m   [2m 1042 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1043 [0m[2m│   │   [0m[94melif[0m asyncio.iscoroutine(init_response):                     [31m│[0m
[31m│[0m [31m❱ [0m 1044 [2m│   │   │   [0mresponse = [94mawait[0m _resolve_dispatched_chat_response(init_ [31m│[0m
[31m│[0m   [2m 1045 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1046 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1047 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1114 in _resolve_dispatched_chat_response                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1111 [0m[94masync[0m [94mdef[0m[90m [0m[92m_resolve_dispatched_chat_response[0m(                         [31m│[0m
[31m│[0m   [2m 1112 [0m[2m│   [0mpending: Coroutine[[96mobject[0m, [96mobject[0m, ModelResponse | CustomStreamW [31m│[0m
[31m│[0m   [2m 1113 [0m) -> ModelResponse | CustomStreamWrapper:                            [31m│[0m
[31m│[0m [31m❱ [0m 1114 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m pending[0m                                             [31m│[0m
[31m│[0m   [2m 1115 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1116 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1117 [0m[94mdef[0m[90m [0m[92m_model_response_from_cached_dict[0m(cached_response_dict: Mapping[[96ms[0m [31m│[0m
[31m│[0m         ModelResponse:                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1356 in transform_then_dispatch [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1353 [0m[2m│   │   │   │   │   [0m[94mif[0m [96misinstance[0m(provider_config, SignsRequestsWith [31m│[0m
[31m│[0m   [2m 1354 [0m[2m│   │   │   │   │   [0m[94melse[0m asyncio.to_thread(sign_and_log, transformed [31m│[0m
[31m│[0m   [2m 1355 [0m[2m│   │   │   │   [0m)                                                    [31m│[0m
[31m│[0m [31m❱ [0m 1356 [2m│   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m dispatch_async(*signed_request)[0m         [31m│[0m
[31m│[0m   [2m 1357 [0m[2m│   │   │   [0m                                                         [31m│[0m
[31m│[0m   [2m 1358 [0m[2m│   │   │   [0m[94mreturn[0m transform_then_dispatch()                         [31m│[0m
[31m│[0m   [2m 1359 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1148 in async_completion        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1145 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1146 [0m[2m│   │   │   [0masync_httpx_client = client                              [31m│[0m
[31m│[0m   [2m 1147 [0m[2m│   │   [0m                                                             [31m│[0m
[31m│[0m [31m❱ [0m 1148 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._make_common_async_call([0m        [31m│[0m
[31m│[0m   [2m 1149 [0m[2m│   │   │   [0m[1;4masync_httpx_client=async_httpx_client,[0m                   [31m│[0m
[31m│[0m   [2m 1150 [0m[2m│   │   │   [0m[1;4mprovider_config=provider_config,[0m                         [31m│[0m
[31m│[0m   [2m 1151 [0m[2m│   │   │   [0m[1;4mapi_base=api_base,[0m                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1034 in _make_common_async_call [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1031 [0m[2m│   │   [0mresponse: httpx.Response | [94mNone[0m = [94mNone[0m                       [31m│[0m
[31m│[0m   [2m 1032 [0m[2m│   │   [0m[94mfor[0m i [95min[0m [96mrange[0m([96mmax[0m(max_retry_on_unprocessable_entity_error,  [31m│[0m
[31m│[0m   [2m 1033 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 1034 [2m│   │   │   │   [0mresponse = [94mawait[0m async_httpx_client.post(            [31m│[0m
[31m│[0m   [2m 1035 [0m[2m│   │   │   │   │   [0murl=api_base,                                    [31m│[0m
[31m│[0m   [2m 1036 [0m[2m│   │   │   │   │   [0mheaders=headers,                                 [31m│[0m
[31m│[0m   [2m 1037 [0m[2m│   │   │   │   │   [0mdata=(signed_json_body [94mif[0m signed_json_body [95mis[0m [95mno[0m [31m│[0m
[31m│[0m         json.dumps(data)),                                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/litellm_core_utils/[0m[1mlogging_utils.py[0m:414 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m411 [0m[2m│   │   │   [0mparent_otel_span: Final =                                  [31m│[0m
[31m│[0m       _get_parent_otel_span_from_logging_obj(logging_obj)                    [31m│[0m
[31m│[0m   [2m412 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m413 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m414 [2m│   │   │   │   [0mresult: Final = [94mawait[0m func(*args, **kwargs)            [31m│[0m
[31m│[0m   [2m415 [0m[2m│   │   │   │   [0m[94mreturn[0m result                                          [31m│[0m
[31m│[0m   [2m416 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m417 [0m[2m│   │   │   │   [0mend_time: Final = datetime.now()                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mhttp_handler.py[0m:1093 in post                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1090 [0m[2m│   │   │   │   [0mfiles=files,                                          [31m│[0m
[31m│[0m   [2m1091 [0m[2m│   │   │   │   [0mcontent=request_content,                              [31m│[0m
[31m│[0m   [2m1092 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m [31m❱ [0m1093 [2m│   │   │   [0mresponse: Final = [94mawait[0m [96mself[0m.client.send(req, stream=stre [31m│[0m
[31m│[0m   [2m1094 [0m[2m│   │   │   [0m[94mif[0m stream:                                                [31m│[0m
[31m│[0m   [2m1095 [0m[2m│   │   │   │   [0manchor_handler_to(response, [96mself[0m)                     [31m│[0m
[31m│[0m   [2m1096 [0m[2m│   │   │   [0mresponse.raise_for_status()                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1629 in send                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1626 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1627 [0m[2m│   │   [0mauth = [96mself[0m._build_request_auth(request, auth)                [31m│[0m
[31m│[0m   [2m1628 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m [31m❱ [0m1629 [2m│   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_handling_auth([0m                    [31m│[0m
[31m│[0m   [2m1630 [0m[2m│   │   │   [0m[1;4mrequest,[0m                                                  [31m│[0m
[31m│[0m   [2m1631 [0m[2m│   │   │   [0m[1;4mauth=auth,[0m                                                [31m│[0m
[31m│[0m   [2m1632 [0m[2m│   │   │   [0m[1;4mfollow_redirects=follow_redirects,[0m                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1657 in _send_handling_auth                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1654 [0m[2m│   │   │   [0mrequest = [94mawait[0m auth_flow.[92m__anext__[0m()                     [31m│[0m
[31m│[0m   [2m1655 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m   [2m1656 [0m[2m│   │   │   [0m[94mwhile[0m [94mTrue[0m:                                               [31m│[0m
[31m│[0m [31m❱ [0m1657 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._send_handling_redirects(       [31m│[0m
[31m│[0m   [2m1658 [0m[2m│   │   │   │   │   [0mrequest,                                          [31m│[0m
[31m│[0m   [2m1659 [0m[2m│   │   │   │   │   [0mfollow_redirects=follow_redirects,                [31m│[0m
[31m│[0m   [2m1660 [0m[2m│   │   │   │   │   [0mhistory=history,                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1694 in _send_handling_redirects                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1691 [0m[2m│   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mrequest[0m[33m"[0m]:                 [31m│[0m
[31m│[0m   [2m1692 [0m[2m│   │   │   │   [0m[94mawait[0m hook(request)                                   [31m│[0m
[31m│[0m   [2m1693 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m [31m❱ [0m1694 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_single_request(request)[0m       [31m│[0m
[31m│[0m   [2m1695 [0m[2m│   │   │   [0m[94mtry[0m:                                                      [31m│[0m
[31m│[0m   [2m1696 [0m[2m│   │   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mresponse[0m[33m"[0m]:            [31m│[0m
[31m│[0m   [2m1697 [0m[2m│   │   │   │   │   [0m[94mawait[0m hook(response)                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1730 in _send_single_request                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1727 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m   [2m1728 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1729 [0m[2m│   │   [0m[94mwith[0m request_context(request=request):                        [31m│[0m
[31m│[0m [31m❱ [0m1730 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m transport.handle_async_request(request)[0m  [31m│[0m
[31m│[0m   [2m1731 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1732 [0m[2m│   │   [0m[94massert[0m [96misinstance[0m(response.stream, AsyncByteStream)           [31m│[0m
[31m│[0m   [2m1733 [0m[2m│   │   [0mresponse.request = request                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:482 in handle_async_request    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m479 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m480 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m   [2m481 [0m[2m│   │   │   [0m[94mwith[0m map_aiohttp_exceptions():                             [31m│[0m
[31m│[0m [31m❱ [0m482 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._make_aiohttp_request(           [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   [0mclient_session=client_session,                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   [0mrequest=request,                                   [31m│[0m
[31m│[0m   [2m485 [0m[2m│   │   │   │   │   [0mtimeout=timeout,                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:445 in _make_aiohttp_request   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m442 [0m[2m│   │   [0m[2m# not a valid value for aiohttp's ssl parameter).[0m              [31m│[0m
[31m│[0m   [2m443 [0m[2m│   │   [0mssl_option: Final[AiohttpSslRequestOption] = _NO_SSL_OVERRIDE  [31m│[0m
[31m│[0m       [94mNone[0m [94melse[0m {[33m"[0m[33mssl[0m[33m"[0m: ssl_verify}                                          [31m│[0m
[31m│[0m   [2m444 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m [31m❱ [0m445 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m client_session.request([0m                [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   [0m[1;4mmethod=request.method,[0m                                     [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   [0m[1;4murl=YarlURL([0m[1;4;96mstr[0m[1;4m(request.url), encoded=[0m[1;4;94mTrue[0m[1;4m),[0m               [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   [0m[1;4mheaders=request.headers,[0m                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:1756 in __aenter__                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1753 [0m[2m│   │   [0m[94mreturn[0m [96mself[0m.[92m__await__[0m()                                       [31m│[0m
[31m│[0m   [2m1754 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1755 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aenter__[0m([96mself[0m) -> _RetType_co:                        [31m│[0m
[31m│[0m [31m❱ [0m1756 [2m│   │   [0m[96mself[0m._resp: _RetType_co = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._coro[0m                    [31m│[0m
[31m│[0m   [2m1757 [0m[2m│   │   [0m[94mreturn[0m [94mawait[0m [96mself[0m._resp.[92m__aenter__[0m()  [2m# type: ignore[return-v[0m [31m│[0m
[31m│[0m   [2m1758 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1759 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aexit__[0m(                                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:900 in _request                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 897 [0m[2m│   │   │   │   │   │   [0mhandler = _connect_and_send_request           [31m│[0m
[31m│[0m   [2m 898 [0m[2m│   │   │   │   │   [0m                                                  [31m│[0m
[31m│[0m   [2m 899 [0m[2m│   │   │   │   │   [0m[94mtry[0m:                                              [31m│[0m
[31m│[0m [31m❱ [0m 900 [2m│   │   │   │   │   │   [0mresp = [94mawait[0m handler(req)                     [31m│[0m
[31m│[0m   [2m 901 [0m[2m│   │   │   │   │   [0m[2m# Client connector errors should not be retried[0m   [31m│[0m
[31m│[0m   [2m 902 [0m[2m│   │   │   │   │   [0m[94mexcept[0m (                                          [31m│[0m
[31m│[0m   [2m 903 [0m[2m│   │   │   │   │   │   [0mConnectionTimeoutError,                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:878 in _connect_and_send_request                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 875 [0m[2m│   │   │   │   │   │   [0m[94mtry[0m:                                          [31m│[0m
[31m│[0m   [2m 876 [0m[2m│   │   │   │   │   │   │   [0mresp = [94mawait[0m req.send(conn)               [31m│[0m
[31m│[0m   [2m 877 [0m[2m│   │   │   │   │   │   │   [0m[94mtry[0m:                                      [31m│[0m
[31m│[0m [31m❱ [0m 878 [2m│   │   │   │   │   │   │   │   [0m[94mawait[0m resp.start(conn)                [31m│[0m
[31m│[0m   [2m 879 [0m[2m│   │   │   │   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                     [31m│[0m
[31m│[0m   [2m 880 [0m[2m│   │   │   │   │   │   │   │   [0mresp.close()                          [31m│[0m
[31m│[0m   [2m 881 [0m[2m│   │   │   │   │   │   │   │   [0m[94mraise[0m                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient_reqrep.py[0m:745 in start                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 742 [0m[2m│   │   │   │   [0m[2m# read response[0m                                       [31m│[0m
[31m│[0m   [2m 743 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                  [31m│[0m
[31m│[0m   [2m 744 [0m[2m│   │   │   │   │   [0mprotocol = [96mself[0m._protocol                         [31m│[0m
[31m│[0m [31m❱ [0m 745 [2m│   │   │   │   │   [0mmessage, payload = [94mawait[0m protocol.read()  [2m# type:[0m [31m│[0m
[31m│[0m   [2m 746 [0m[2m│   │   │   │   [0m[1;4;94mexcept[0m[1;4m http.HttpProcessingError [0m[1;4;94mas[0m[1;4m exc:[0m               [31m│[0m
[31m│[0m   [2m 747 [0m[2m│   │   │   │   │   [0m[1;4;94mraise[0m[1;4m ClientResponseError([0m                        [31m│[0m
[31m│[0m   [2m 748 [0m[2m│   │   │   │   │   │   [0m[1;4;96mself[0m[1;4m.request_info,[0m                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mstreams.py[0m:716 in read                                                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m713 [0m[2m│   │   │   [0m[94massert[0m [95mnot[0m [96mself[0m._waiter                                    [31m│[0m
[31m│[0m   [2m714 [0m[2m│   │   │   [0m[96mself[0m._waiter = [96mself[0m._loop.create_future()                  [31m│[0m
[31m│[0m   [2m715 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m716 [2m│   │   │   │   [0m[94mawait[0m [96mself[0m._waiter                                     [31m│[0m
[31m│[0m   [2m717 [0m[2m│   │   │   [0m[94mexcept[0m (asyncio.CancelledError, asyncio.TimeoutError):     [31m│[0m
[31m│[0m   [2m718 [0m[2m│   │   │   │   [0m[96mself[0m._waiter = [94mNone[0m                                    [31m│[0m
[31m│[0m   [2m719 [0m[2m│   │   │   │   [0m[1;4;94mraise[0m                                                  [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mCancelledError[0m

[3mThe above exception was the direct cause of the following exception:[0m

[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1msession_concurrent_turn.py[0m:182 in analyze_turn  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m179 [0m[2;33m│   [0m[33mto keep the generated answer or store an acknowledgement instead.[0m  [31m│[0m
[31m│[0m   [2m180 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m181 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m182 [2m│   │   [0m[94mreturn[0m [94mawait[0m asyncio.wait_for(                                 [31m│[0m
[31m│[0m   [2m183 [0m[2m│   │   │   [0manalyze_turn_for_session_context(                          [31m│[0m
[31m│[0m   [2m184 [0m[2m│   │   │   │   [0msnapshot.raw_message,                                  [31m│[0m
[31m│[0m   [2m185 [0m[2m│   │   │   │   [0mprevious_question=snapshot.previous_question,          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:519 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 516 [0m[2m│   │   [0m[94mexcept[0m exceptions.CancelledError [94mas[0m exc:                      [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m [31m❱ [0m 519 [2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m   [2m 520 [0m[2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtimeouts.py[0m:115 in __aexit__                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m112 [0m[2m│   │   │   [0m[94mif[0m [96mself[0m._task.uncancel() <= [96mself[0m._cancelling [95mand[0m exc_type  [31m│[0m
[31m│[0m       exceptions.CancelledError:                                             [31m│[0m
[31m│[0m   [2m113 [0m[2m│   │   │   │   [0m[2m# Since there are no new cancel requests, we're[0m        [31m│[0m
[31m│[0m   [2m114 [0m[2m│   │   │   │   [0m[2m# handling this.[0m                                       [31m│[0m
[31m│[0m [31m❱ [0m115 [2m│   │   │   │   [0m[1;4;94mraise[0m[1;4m [0m[1;4;96mTimeoutError[0m[1;4m [0m[1;4;94mfrom[0m[1;4;90m [0m[1;4;96mexc_val[0m                        [31m│[0m
[31m│[0m   [2m116 [0m[2m│   │   [0m[94melif[0m [96mself[0m._state [95mis[0m _State.ENTERED:                            [31m│[0m
[31m│[0m   [2m117 [0m[2m│   │   │   [0m[96mself[0m._state = _State.EXITED                                [31m│[0m
[31m│[0m   [2m118 [0m                                                                       [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mTimeoutError[0m


[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:520 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m 519 [0m[2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m [31m❱ [0m 520 [2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m   [2m 523 [0m[2;90m│   [0m[33m"""Internal helper for wait().[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1mfeedback_detection.py[0m:121 in                    [31m│[0m
[31m│[0m analyze_turn_for_session_context                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m118 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m119 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m120 [0m[2m│   │   [0m[94mwith[0m caller_scope([33m"[0m[33manalyze_turn_for_session_context[0m[33m"[0m):         [31m│[0m
[31m│[0m [31m❱ [0m121 [2m│   │   │   [0mresult = [94mawait[0m LLMGateway.acreate_structured_output(       [31m│[0m
[31m│[0m   [2m122 [0m[2m│   │   │   │   [0mtext_input=text_input,                                 [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   │   │   [0msystem_prompt=system_prompt,                           [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   │   │   [0mresponse_model=SessionTurnAnalysis,                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:103 in _capture_llm_call_after        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m100 [0m[2;33m│   [0m[33mfrom the call is re-raised unchanged after it is recorded.[0m         [31m│[0m
[31m│[0m   [2m101 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m102 [0m[2m│   [0m[94mif[0m [95mnot[0m capture_enabled():                                          [31m│[0m
[31m│[0m [31m❱ [0m103 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m coro[0m                                              [31m│[0m
[31m│[0m   [2m104 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m105 [0m[2m│   [0mmodel = get_llm_context_config().llm_model                         [31m│[0m
[31m│[0m   [2m106 [0m[2m│   [0mstarted_at = datetime.now(timezone.utc)                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:166 in _fail_fast_on_quota            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m163 [0m[2;33m│   [0m[33mpaths the same 402.[0m                                                [31m│[0m
[31m│[0m   [2m164 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m165 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m166 [2m│   │   [0m[94mreturn[0m [94mawait[0m coro                                              [31m│[0m
[31m│[0m   [2m167 [0m[2m│   [0m[1;4;94mexcept[0m[1;4m [0m[1;4;96mException[0m[1;4m [0m[1;4;94mas[0m[1;4m error:[0m                                         [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[1;4mraise_if_budget_exhausted(error)[0m                               [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0m[1;4mraise_if_quota_error(error)[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:67 in _record_session_usage_after     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 64 [0m[2;33m│   [0m[33many active session tracker. Failures never propagate — usage[0m       [31m│[0m
[31m│[0m   [2m 65 [0m[2;33m│   [0m[33maccounting is strictly auxiliary.[0m                                  [31m│[0m
[31m│[0m   [2m 66 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m [31m❱ [0m 67 [2m│   [0mresult = [1;4;94mawait[0m[1;4m coro[0m                                                [31m│[0m
[31m│[0m   [2m 68 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m   [2m 69 [0m[2m│   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96msession_lifecycle[0m[4;96m.[0m[4;96musage_tracking[0m[90m [0m[94mimport[0m re [31m│[0m
[31m│[0m   [2m 70 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/modules/observability/[0m[1mget_observe.py[0m:157 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m154 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96mobservability[0m[4;96m.[0m[4;96mtrace_context[0m[90m [0m[94mim[0m [31m│[0m
[31m│[0m       is_tracing_enabled                                                     [31m│[0m
[31m│[0m   [2m155 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m156 [0m[2m│   │   │   │   │   [0m[94mif[0m [95mnot[0m is_tracing_enabled():                       [31m│[0m
[31m│[0m [31m❱ [0m157 [2m│   │   │   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m wrapped(*args, **kwargs)[0m          [31m│[0m
[31m│[0m   [2m158 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m159 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mopentelemetry[0m[4;96m.[0m[4;96mtrace[0m[90m [0m[94mimport[0m SpanKind           [31m│[0m
[31m│[0m   [2m160 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:232 in async_wrapped                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m229 [0m[2m│   │   │   [0mstats.clear()                                              [31m│[0m
[31m│[0m   [2m230 [0m[2m│   │   │   [0mcopy._local.statistics = stats  [2m# noqa: SLF001[0m             [31m│[0m
[31m│[0m   [2m231 [0m[2m│   │   │   [0m[96mself[0m._local.statistics = stats                             [31m│[0m
[31m│[0m [31m❱ [0m232 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m copy(fn, *args, **kwargs)[0m  [2m# type: ignore[typ[0m [31m│[0m
[31m│[0m   [2m233 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m234 [0m[2m│   │   [0m[2m# Preserve attributes[0m                                          [31m│[0m
[31m│[0m   [2m235 [0m[2m│   │   [0masync_wrapped.retry = [96mself[0m  [2m# type: ignore[attr-defined][0m       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:126 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   [0mretry_state = RetryCallState(retry_object=[96mself[0m, fn=fn, args=ar [31m│[0m
[31m│[0m   [2m125 [0m[2m│   │   [0m[94mwhile[0m [94mTrue[0m:                                                    [31m│[0m
[31m│[0m [31m❱ [0m126 [2m│   │   │   [0mdo = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m.iter(retry_state=retry_state)[0m              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:171 in iter                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[96mself[0m._begin_iter(retry_state)                                  [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0mresult = [94mNone[0m                                                  [31m│[0m
[31m│[0m   [2m170 [0m[2m│   │   [0m[94mfor[0m action [95min[0m [96mself[0m.iter_state.actions:                         [31m│[0m
[31m│[0m [31m❱ [0m171 [2m│   │   │   [0mresult = [1;4;94mawait[0m[1;4m action(retry_state)[0m                         [31m│[0m
[31m│[0m   [2m172 [0m[2m│   │   [0m[94mreturn[0m result                                                  [31m│[0m
[31m│[0m   [2m173 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m174 [0m[2m│   [0m[1;95m@override[0m                                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m_utils.py[0m:130 in inner                                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   [0m[94mreturn[0m call                                                    [31m│[0m
[31m│[0m   [2m128 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92minner[0m(*args: typing.Any, **kwargs: typing.Any) -> typing [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   [0m[94mreturn[0m [1;4mcall(*args, **kwargs)[0m                                   [31m│[0m
[31m│[0m   [2m131 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m132 [0m[2m│   [0m[94mreturn[0m inner                                                       [31m│[0m
[31m│[0m   [2m133 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m__init__.py[0m:462 in <lambda>                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m459 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m460 [0m[2m│   [0m[94mdef[0m[90m [0m[92m_post_retry_check_actions[0m([96mself[0m, retry_state: [33m"[0m[33mRetryCallState[0m[33m"[0m) [31m│[0m
[31m│[0m   [2m461 [0m[2m│   │   [0m[94mif[0m [95mnot[0m ([96mself[0m.iter_state.is_explicit_retry [95mor[0m [96mself[0m.iter_state.r [31m│[0m
[31m│[0m [31m❱ [0m462 [2m│   │   │   [0m[96mself[0m._add_action_func([94mlambda[0m rs: [1;4mrs.outcome.result()[0m)      [31m│[0m
[31m│[0m   [2m463 [0m[2m│   │   │   [0m[94mreturn[0m                                                     [31m│[0m
[31m│[0m   [2m464 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m465 [0m[2m│   │   [0m[94mif[0m [96mself[0m.after [95mis[0m [95mnot[0m [94mNone[0m:                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:449 in result                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   │   [0m[94mif[0m [96mself[0m._state [95min[0m [CANCELLED, CANCELLED_AND_NOTIFIED]: [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   │   │   [0m[94mraise[0m CancelledError()                             [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   │   [0m[94melif[0m [96mself[0m._state == FINISHED:                          [31m│[0m
[31m│[0m [31m❱ [0m449 [2m│   │   │   │   │   [0m[94mreturn[0m [96mself[0m.__get_result()                         [31m│[0m
[31m│[0m   [2m450 [0m[2m│   │   │   │   [0m                                                       [31m│[0m
[31m│[0m   [2m451 [0m[2m│   │   │   │   [0m[96mself[0m._condition.wait(timeout)                          [31m│[0m
[31m│[0m   [2m452 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:401 in __get_result          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m398 [0m[2m│   [0m[94mdef[0m[90m [0m[92m__get_result[0m([96mself[0m):                                            [31m│[0m
[31m│[0m   [2m399 [0m[2m│   │   [0m[94mif[0m [96mself[0m._exception:                                            [31m│[0m
[31m│[0m   [2m400 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m401 [2m│   │   │   │   [0m[94mraise[0m [96mself[0m._exception                                  [31m│[0m
[31m│[0m   [2m402 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m403 [0m[2m│   │   │   │   [0m[2m# Break a reference cycle with the exception in self._[0m [31m│[0m
[31m│[0m   [2m404 [0m[2m│   │   │   │   [0m[1;4;96mself[0m = [94mNone[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:130 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   │   │   │   │   [0mresult = [94mawait[0m fn(*args, **kwargs)             [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   │   │   │   [0m[94melse[0m:                                              [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   │   │   │   │   [0mresult = fn(*args, **kwargs)                   [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:547 in acreate_structured_output                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m544 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m545 [0m[2m│   │   [0mstructured_model = cast([96mtype[0m[BaseModel], response_model)       [31m│[0m
[31m│[0m   [2m546 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m [31m❱ [0m547 [2m│   │   │   [0mresult = [94mawait[0m [96mself[0m._acreate_structured(                   [31m│[0m
[31m│[0m   [2m548 [0m[2m│   │   │   │   [0mtext_input,                                            [31m│[0m
[31m│[0m   [2m549 [0m[2m│   │   │   │   [0msystem_prompt,                                         [31m│[0m
[31m│[0m   [2m550 [0m[2m│   │   │   │   [0mstructured_model,                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:485 in _acreate_structured                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m482 [0m[2m│   │   │   │   │   │   │   [0mresponse_model.[91m__name__[0m,                   [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   │   │   [0merror,                                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   │   [0m)                                              [31m│[0m
[31m│[0m [31m❱ [0m485 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._acreate_json_fallback([0m                      [31m│[0m
[31m│[0m   [2m486 [0m[2m│   │   │   [0m[1;4mtext_input,[0m                                                [31m│[0m
[31m│[0m   [2m487 [0m[2m│   │   │   [0m[1;4msystem_prompt,[0m                                             [31m│[0m
[31m│[0m   [2m488 [0m[2m│   │   │   [0m[1;4mresponse_model,[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:379 in _acreate_json_fallback                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m376 [0m[2m│   │   │   │   [0m)                                                      [31m│[0m
[31m│[0m   [2m377 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m378 [0m[2m│   │   │   [0m[94masync[0m [94mwith[0m llm_rate_limiter_context_manager():             [31m│[0m
[31m│[0m [31m❱ [0m379 [2m│   │   │   │   [0mresponse = [1;4;94mawait[0m[1;4m litellm.acompletion([0m                  [31m│[0m
[31m│[0m   [2m380 [0m[2m│   │   │   │   │   [0m[1;4mmodel=model,[0m                                       [31m│[0m
[31m│[0m   [2m381 [0m[2m│   │   │   │   │   [0m[1;4mmessages=[[0m                                         [31m│[0m
[31m│[0m   [2m382 [0m[2m│   │   │   │   │   │   [0m[1;4m{[0m[1;4;33m"[0m[1;4;33mrole[0m[1;4;33m"[0m[1;4m: [0m[1;4;33m"[0m[1;4;33msystem[0m[1;4;33m"[0m[1;4m, [0m[1;4;33m"[0m[1;4;33mcontent[0m[1;4;33m"[0m[1;4m: augmented_system[0m [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/chat_completions/[0m[1mdispatch.py[0m:130 in acompletion                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m                                                                       [31m│[0m
[31m│[0m   [2m128 [0m[94masync[0m [94mdef[0m[90m [0m[92macompletion[0m(*args: [96mobject[0m, **kwargs: [96mobject[0m) -> ChatResult:  [31m│[0m
[31m│[0m       [2mpreserve the public call shape[0m                                         [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0mpython: Final = _PYTHON_ACOMPLETION                                [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m _ADISPATCH.arun([0m                                      [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   [0m[1;4margs,[0m                                                          [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   [0m[1;4m_FLAG.dropped(kwargs),[0m                                         [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   [0m[1;4mpython=python,[0m                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/rust_bridge/[0m[1mdispatch.py[0m:108 in arun                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m105 [0m[2m│   │   │   │   [0mrules=selected_rules,                                  [31m│[0m
[31m│[0m   [2m106 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m107 [0m[2m│   │   [0m[94mif[0m [95mnot[0m catalog.rust_might_handle([96mself[0m.route, selected_rules):  [31m│[0m
[31m│[0m [31m❱ [0m108 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m python(*args, **kwargs)[0m                       [31m│[0m
[31m│[0m   [2m109 [0m[2m│   │   [0mrequest: Final = [96mself[0m.request(args, kwargs)                    [31m│[0m
[31m│[0m   [2m110 [0m[2m│   │   [0m[94mif[0m request [95mis[0m [94mNone[0m:                                            [31m│[0m
[31m│[0m   [2m111 [0m[2m│   │   │   [0m[94mreturn[0m [94mawait[0m python(*args, **kwargs)                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mutils.py[0m:2891 in wrapper_async                                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 2888 [0m[2m│   │   │   │   [0m[94melse[0m kwargs                                          [31m│[0m
[31m│[0m   [2m 2889 [0m[2m│   │   │   [0m)                                                        [31m│[0m
[31m│[0m   [2m 2890 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 2891 [2m│   │   │   │   [0mresult = [94mawait[0m original_function(*args, **call_kwarg [31m│[0m
[31m│[0m   [2m 2892 [0m[2m│   │   │   [0m[94mexcept[0m [96mException[0m [94mas[0m deployment_error:                    [31m│[0m
[31m│[0m   [2m 2893 [0m[2m│   │   │   │   [0m_deployment_call_end_time = datetime.datetime.now()  [31m│[0m
[31m│[0m         [2mmatches the naive datetimes this whole function already times start_[0m [31m│[0m
[31m│[0m   [2m 2894 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1044 in acompletion                                           [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1041 [0m[2m│   │   │   │   [0mresponse = _model_response_from_cached_dict(init_res [31m│[0m
[31m│[0m   [2m 1042 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1043 [0m[2m│   │   [0m[94melif[0m asyncio.iscoroutine(init_response):                     [31m│[0m
[31m│[0m [31m❱ [0m 1044 [2m│   │   │   [0mresponse = [94mawait[0m _resolve_dispatched_chat_response(init_ [31m│[0m
[31m│[0m   [2m 1045 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1046 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1047 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1114 in _resolve_dispatched_chat_response                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1111 [0m[94masync[0m [94mdef[0m[90m [0m[92m_resolve_dispatched_chat_response[0m(                         [31m│[0m
[31m│[0m   [2m 1112 [0m[2m│   [0mpending: Coroutine[[96mobject[0m, [96mobject[0m, ModelResponse | CustomStreamW [31m│[0m
[31m│[0m   [2m 1113 [0m) -> ModelResponse | CustomStreamWrapper:                            [31m│[0m
[31m│[0m [31m❱ [0m 1114 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m pending[0m                                             [31m│[0m
[31m│[0m   [2m 1115 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1116 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1117 [0m[94mdef[0m[90m [0m[92m_model_response_from_cached_dict[0m(cached_response_dict: Mapping[[96ms[0m [31m│[0m
[31m│[0m         ModelResponse:                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1356 in transform_then_dispatch [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1353 [0m[2m│   │   │   │   │   [0m[94mif[0m [96misinstance[0m(provider_config, SignsRequestsWith [31m│[0m
[31m│[0m   [2m 1354 [0m[2m│   │   │   │   │   [0m[94melse[0m asyncio.to_thread(sign_and_log, transformed [31m│[0m
[31m│[0m   [2m 1355 [0m[2m│   │   │   │   [0m)                                                    [31m│[0m
[31m│[0m [31m❱ [0m 1356 [2m│   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m dispatch_async(*signed_request)[0m         [31m│[0m
[31m│[0m   [2m 1357 [0m[2m│   │   │   [0m                                                         [31m│[0m
[31m│[0m   [2m 1358 [0m[2m│   │   │   [0m[94mreturn[0m transform_then_dispatch()                         [31m│[0m
[31m│[0m   [2m 1359 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1148 in async_completion        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1145 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1146 [0m[2m│   │   │   [0masync_httpx_client = client                              [31m│[0m
[31m│[0m   [2m 1147 [0m[2m│   │   [0m                                                             [31m│[0m
[31m│[0m [31m❱ [0m 1148 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._make_common_async_call([0m        [31m│[0m
[31m│[0m   [2m 1149 [0m[2m│   │   │   [0m[1;4masync_httpx_client=async_httpx_client,[0m                   [31m│[0m
[31m│[0m   [2m 1150 [0m[2m│   │   │   [0m[1;4mprovider_config=provider_config,[0m                         [31m│[0m
[31m│[0m   [2m 1151 [0m[2m│   │   │   [0m[1;4mapi_base=api_base,[0m                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1034 in _make_common_async_call [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1031 [0m[2m│   │   [0mresponse: httpx.Response | [94mNone[0m = [94mNone[0m                       [31m│[0m
[31m│[0m   [2m 1032 [0m[2m│   │   [0m[94mfor[0m i [95min[0m [96mrange[0m([96mmax[0m(max_retry_on_unprocessable_entity_error,  [31m│[0m
[31m│[0m   [2m 1033 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 1034 [2m│   │   │   │   [0mresponse = [94mawait[0m async_httpx_client.post(            [31m│[0m
[31m│[0m   [2m 1035 [0m[2m│   │   │   │   │   [0murl=api_base,                                    [31m│[0m
[31m│[0m   [2m 1036 [0m[2m│   │   │   │   │   [0mheaders=headers,                                 [31m│[0m
[31m│[0m   [2m 1037 [0m[2m│   │   │   │   │   [0mdata=(signed_json_body [94mif[0m signed_json_body [95mis[0m [95mno[0m [31m│[0m
[31m│[0m         json.dumps(data)),                                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/litellm_core_utils/[0m[1mlogging_utils.py[0m:414 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m411 [0m[2m│   │   │   [0mparent_otel_span: Final =                                  [31m│[0m
[31m│[0m       _get_parent_otel_span_from_logging_obj(logging_obj)                    [31m│[0m
[31m│[0m   [2m412 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m413 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m414 [2m│   │   │   │   [0mresult: Final = [94mawait[0m func(*args, **kwargs)            [31m│[0m
[31m│[0m   [2m415 [0m[2m│   │   │   │   [0m[94mreturn[0m result                                          [31m│[0m
[31m│[0m   [2m416 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m417 [0m[2m│   │   │   │   [0mend_time: Final = datetime.now()                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mhttp_handler.py[0m:1093 in post                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1090 [0m[2m│   │   │   │   [0mfiles=files,                                          [31m│[0m
[31m│[0m   [2m1091 [0m[2m│   │   │   │   [0mcontent=request_content,                              [31m│[0m
[31m│[0m   [2m1092 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m [31m❱ [0m1093 [2m│   │   │   [0mresponse: Final = [94mawait[0m [96mself[0m.client.send(req, stream=stre [31m│[0m
[31m│[0m   [2m1094 [0m[2m│   │   │   [0m[94mif[0m stream:                                                [31m│[0m
[31m│[0m   [2m1095 [0m[2m│   │   │   │   [0manchor_handler_to(response, [96mself[0m)                     [31m│[0m
[31m│[0m   [2m1096 [0m[2m│   │   │   [0mresponse.raise_for_status()                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1629 in send                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1626 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1627 [0m[2m│   │   [0mauth = [96mself[0m._build_request_auth(request, auth)                [31m│[0m
[31m│[0m   [2m1628 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m [31m❱ [0m1629 [2m│   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_handling_auth([0m                    [31m│[0m
[31m│[0m   [2m1630 [0m[2m│   │   │   [0m[1;4mrequest,[0m                                                  [31m│[0m
[31m│[0m   [2m1631 [0m[2m│   │   │   [0m[1;4mauth=auth,[0m                                                [31m│[0m
[31m│[0m   [2m1632 [0m[2m│   │   │   [0m[1;4mfollow_redirects=follow_redirects,[0m                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1657 in _send_handling_auth                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1654 [0m[2m│   │   │   [0mrequest = [94mawait[0m auth_flow.[92m__anext__[0m()                     [31m│[0m
[31m│[0m   [2m1655 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m   [2m1656 [0m[2m│   │   │   [0m[94mwhile[0m [94mTrue[0m:                                               [31m│[0m
[31m│[0m [31m❱ [0m1657 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._send_handling_redirects(       [31m│[0m
[31m│[0m   [2m1658 [0m[2m│   │   │   │   │   [0mrequest,                                          [31m│[0m
[31m│[0m   [2m1659 [0m[2m│   │   │   │   │   [0mfollow_redirects=follow_redirects,                [31m│[0m
[31m│[0m   [2m1660 [0m[2m│   │   │   │   │   [0mhistory=history,                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1694 in _send_handling_redirects                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1691 [0m[2m│   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mrequest[0m[33m"[0m]:                 [31m│[0m
[31m│[0m   [2m1692 [0m[2m│   │   │   │   [0m[94mawait[0m hook(request)                                   [31m│[0m
[31m│[0m   [2m1693 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m [31m❱ [0m1694 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_single_request(request)[0m       [31m│[0m
[31m│[0m   [2m1695 [0m[2m│   │   │   [0m[94mtry[0m:                                                      [31m│[0m
[31m│[0m   [2m1696 [0m[2m│   │   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mresponse[0m[33m"[0m]:            [31m│[0m
[31m│[0m   [2m1697 [0m[2m│   │   │   │   │   [0m[94mawait[0m hook(response)                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1730 in _send_single_request                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1727 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m   [2m1728 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1729 [0m[2m│   │   [0m[94mwith[0m request_context(request=request):                        [31m│[0m
[31m│[0m [31m❱ [0m1730 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m transport.handle_async_request(request)[0m  [31m│[0m
[31m│[0m   [2m1731 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1732 [0m[2m│   │   [0m[94massert[0m [96misinstance[0m(response.stream, AsyncByteStream)           [31m│[0m
[31m│[0m   [2m1733 [0m[2m│   │   [0mresponse.request = request                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:482 in handle_async_request    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m479 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m480 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m   [2m481 [0m[2m│   │   │   [0m[94mwith[0m map_aiohttp_exceptions():                             [31m│[0m
[31m│[0m [31m❱ [0m482 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._make_aiohttp_request(           [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   [0mclient_session=client_session,                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   [0mrequest=request,                                   [31m│[0m
[31m│[0m   [2m485 [0m[2m│   │   │   │   │   [0mtimeout=timeout,                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:445 in _make_aiohttp_request   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m442 [0m[2m│   │   [0m[2m# not a valid value for aiohttp's ssl parameter).[0m              [31m│[0m
[31m│[0m   [2m443 [0m[2m│   │   [0mssl_option: Final[AiohttpSslRequestOption] = _NO_SSL_OVERRIDE  [31m│[0m
[31m│[0m       [94mNone[0m [94melse[0m {[33m"[0m[33mssl[0m[33m"[0m: ssl_verify}                                          [31m│[0m
[31m│[0m   [2m444 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m [31m❱ [0m445 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m client_session.request([0m                [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   [0m[1;4mmethod=request.method,[0m                                     [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   [0m[1;4murl=YarlURL([0m[1;4;96mstr[0m[1;4m(request.url), encoded=[0m[1;4;94mTrue[0m[1;4m),[0m               [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   [0m[1;4mheaders=request.headers,[0m                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:1756 in __aenter__                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1753 [0m[2m│   │   [0m[94mreturn[0m [96mself[0m.[92m__await__[0m()                                       [31m│[0m
[31m│[0m   [2m1754 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1755 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aenter__[0m([96mself[0m) -> _RetType_co:                        [31m│[0m
[31m│[0m [31m❱ [0m1756 [2m│   │   [0m[96mself[0m._resp: _RetType_co = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._coro[0m                    [31m│[0m
[31m│[0m   [2m1757 [0m[2m│   │   [0m[94mreturn[0m [94mawait[0m [96mself[0m._resp.[92m__aenter__[0m()  [2m# type: ignore[return-v[0m [31m│[0m
[31m│[0m   [2m1758 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1759 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aexit__[0m(                                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:900 in _request                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 897 [0m[2m│   │   │   │   │   │   [0mhandler = _connect_and_send_request           [31m│[0m
[31m│[0m   [2m 898 [0m[2m│   │   │   │   │   [0m                                                  [31m│[0m
[31m│[0m   [2m 899 [0m[2m│   │   │   │   │   [0m[94mtry[0m:                                              [31m│[0m
[31m│[0m [31m❱ [0m 900 [2m│   │   │   │   │   │   [0mresp = [94mawait[0m handler(req)                     [31m│[0m
[31m│[0m   [2m 901 [0m[2m│   │   │   │   │   [0m[2m# Client connector errors should not be retried[0m   [31m│[0m
[31m│[0m   [2m 902 [0m[2m│   │   │   │   │   [0m[94mexcept[0m (                                          [31m│[0m
[31m│[0m   [2m 903 [0m[2m│   │   │   │   │   │   [0mConnectionTimeoutError,                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:878 in _connect_and_send_request                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 875 [0m[2m│   │   │   │   │   │   [0m[94mtry[0m:                                          [31m│[0m
[31m│[0m   [2m 876 [0m[2m│   │   │   │   │   │   │   [0mresp = [94mawait[0m req.send(conn)               [31m│[0m
[31m│[0m   [2m 877 [0m[2m│   │   │   │   │   │   │   [0m[94mtry[0m:                                      [31m│[0m
[31m│[0m [31m❱ [0m 878 [2m│   │   │   │   │   │   │   │   [0m[94mawait[0m resp.start(conn)                [31m│[0m
[31m│[0m   [2m 879 [0m[2m│   │   │   │   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                     [31m│[0m
[31m│[0m   [2m 880 [0m[2m│   │   │   │   │   │   │   │   [0mresp.close()                          [31m│[0m
[31m│[0m   [2m 881 [0m[2m│   │   │   │   │   │   │   │   [0m[94mraise[0m                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient_reqrep.py[0m:745 in start                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 742 [0m[2m│   │   │   │   [0m[2m# read response[0m                                       [31m│[0m
[31m│[0m   [2m 743 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                  [31m│[0m
[31m│[0m   [2m 744 [0m[2m│   │   │   │   │   [0mprotocol = [96mself[0m._protocol                         [31m│[0m
[31m│[0m [31m❱ [0m 745 [2m│   │   │   │   │   [0mmessage, payload = [94mawait[0m protocol.read()  [2m# type:[0m [31m│[0m
[31m│[0m   [2m 746 [0m[2m│   │   │   │   [0m[1;4;94mexcept[0m[1;4m http.HttpProcessingError [0m[1;4;94mas[0m[1;4m exc:[0m               [31m│[0m
[31m│[0m   [2m 747 [0m[2m│   │   │   │   │   [0m[1;4;94mraise[0m[1;4m ClientResponseError([0m                        [31m│[0m
[31m│[0m   [2m 748 [0m[2m│   │   │   │   │   │   [0m[1;4;96mself[0m[1;4m.request_info,[0m                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mstreams.py[0m:716 in read                                                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m713 [0m[2m│   │   │   [0m[94massert[0m [95mnot[0m [96mself[0m._waiter                                    [31m│[0m
[31m│[0m   [2m714 [0m[2m│   │   │   [0m[96mself[0m._waiter = [96mself[0m._loop.create_future()                  [31m│[0m
[31m│[0m   [2m715 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m716 [2m│   │   │   │   [0m[94mawait[0m [96mself[0m._waiter                                     [31m│[0m
[31m│[0m   [2m717 [0m[2m│   │   │   [0m[94mexcept[0m (asyncio.CancelledError, asyncio.TimeoutError):     [31m│[0m
[31m│[0m   [2m718 [0m[2m│   │   │   │   [0m[96mself[0m._waiter = [94mNone[0m                                    [31m│[0m
[31m│[0m   [2m719 [0m[2m│   │   │   │   [0m[1;4;94mraise[0m                                                  [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mCancelledError[0m

[3mThe above exception was the direct cause of the following exception:[0m

[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1msession_concurrent_turn.py[0m:182 in analyze_turn  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m179 [0m[2;33m│   [0m[33mto keep the generated answer or store an acknowledgement instead.[0m  [31m│[0m
[31m│[0m   [2m180 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m181 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m182 [2m│   │   [0m[94mreturn[0m [94mawait[0m asyncio.wait_for(                                 [31m│[0m
[31m│[0m   [2m183 [0m[2m│   │   │   [0manalyze_turn_for_session_context(                          [31m│[0m
[31m│[0m   [2m184 [0m[2m│   │   │   │   [0msnapshot.raw_message,                                  [31m│[0m
[31m│[0m   [2m185 [0m[2m│   │   │   │   [0mprevious_question=snapshot.previous_question,          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:519 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 516 [0m[2m│   │   [0m[94mexcept[0m exceptions.CancelledError [94mas[0m exc:                      [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m [31m❱ [0m 519 [2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m   [2m 520 [0m[2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtimeouts.py[0m:115 in __aexit__                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m112 [0m[2m│   │   │   [0m[94mif[0m [96mself[0m._task.uncancel() <= [96mself[0m._cancelling [95mand[0m exc_type  [31m│[0m
[31m│[0m       exceptions.CancelledError:                                             [31m│[0m
[31m│[0m   [2m113 [0m[2m│   │   │   │   [0m[2m# Since there are no new cancel requests, we're[0m        [31m│[0m
[31m│[0m   [2m114 [0m[2m│   │   │   │   [0m[2m# handling this.[0m                                       [31m│[0m
[31m│[0m [31m❱ [0m115 [2m│   │   │   │   [0m[1;4;94mraise[0m[1;4m [0m[1;4;96mTimeoutError[0m[1;4m [0m[1;4;94mfrom[0m[1;4;90m [0m[1;4;96mexc_val[0m                        [31m│[0m
[31m│[0m   [2m116 [0m[2m│   │   [0m[94melif[0m [96mself[0m._state [95mis[0m _State.ENTERED:                            [31m│[0m
[31m│[0m   [2m117 [0m[2m│   │   │   [0m[96mself[0m._state = _State.EXITED                                [31m│[0m
[31m│[0m   [2m118 [0m                                                                       [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mTimeoutError[0m


AegisGraph switched from one flat dataset to separate datasets to improve performance and scalability when handling large volumes of data. This decision can be seen in the Entire checkpoint, which shows the benefits of using multiple datasets for better management and processing of information.

Evidence:
- chunk 1 of document text_9e49d56becf4c95f07228032dd3270c3 (data_id: 81d3addb-6cbd-443e-8a1c-2759b8e241a7, chunk_id: b9fb939a-4504-5717-b9b0-5f50826da7d3): "Source: incident_note.md Dataset: incidents # INC-2041: Checkout API timeouts (sample data) Date: 2026-12-02 Severity: SEV-2 Service: checkout-api Between 14:0…"

AegisGraph switched from one flat dataset to separate datasets likely to improve data organization, scalability, and performance. However, the provided context does not contain information about a specific "Entire checkpoint" that shows this decision was made. More details would be needed to answer the question fully.

Evidence:
- chunk 1 of document text_5ea9844127c7c5c2e9bd7064d5537624 (data_id: 3a3c02ef-4c44-47f3-93db-c3b93023737c, chunk_id: 2e03e199-9896-57e3-a74b-1072a755a947): "Source: review_rules.md Dataset: review_rules # Payment retry review rules (sample data) Created: 2026-12-03 (post-INC-2041 / SUP-877 review) Owner: platform t…"

The provided context does not contain information about AegisGraph switching from one flat dataset to separate datasets, or mention of an "Entire checkpoint" related to this decision. The context is about a customer support ticket regarding duplicate charges for an order, and the resolution to add an idempotency key to payment requests. There is no indication in the given passages that AegisGraph's data structure was changed as described in the question.

Evidence:
- chunk 1 of document text_88b0142ae8702675f63b12cec48fd536 (data_id: 7cb95c36-6377-4785-b936-d06b8e7064c9, chunk_id: 6fea2f6c-eada-5f72-ba81-e4c86804ce19): "Source: support_ticket.md Dataset: tickets # SUP-877: Customer charged twice after checkout timeout (sample data) Opened: 2026-12-02 15:10 UTC Customer: Acme O…"

AegisGraph switched from one flat dataset to separate datasets because the flat baseline could not provide provenance, i.e., it could not say which source each claim came from. This made reviewer verdicts untrustworthy. The entire checkpoint 01M9XY9XNHXBRQNS2VX0BENTPQ shows this decision and refactors memory to isolated datasets (incidents, tickets, review_rules) with ontology provenance.

Evidence:
- chunk 1 of document text_f6e02702be17c0240ec5044e04d0d9de (data_id: e9f6d99e-295b-42ff-81db-f54eb631425d, chunk_id: fd78cb9d-54ab-5095-8891-dfa2d6acaaa4): "Source: checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md Dataset: checkpoints Entire checkpoint: 01M9XY9XNHXBRQNS2VX0BENTPQ Commit: 365c17e Refactor Aegis memory to is…"
Sources:
- incidents :: text_9e49d56becf4c95f07228032dd3270c3
- review_rules :: text_5ea9844127c7c5c2e9bd7064d5537624
- tickets :: text_88b0142ae8702675f63b12cec48fd536
- checkpoints :: text_f6e02702be17c0240ec5044e04d0d9de
```

## Review

Command:
```bash
uv run python aegis.py review data/pr_1042_payment_retry.diff
```

Output:
```text
served_context_ratings.1.rating
  Value error, rating must be one of ['harmful', 'helpful'] [type=value_error, input_value='neutral', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/value_error[0m [[0m[1m[34mcognee.shared.logging_utils[0m][0m

[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:520 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m 519 [0m[2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m [31m❱ [0m 520 [2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m   [2m 523 [0m[2;90m│   [0m[33m"""Internal helper for wait().[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1mfeedback_detection.py[0m:121 in                    [31m│[0m
[31m│[0m analyze_turn_for_session_context                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m118 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m119 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m120 [0m[2m│   │   [0m[94mwith[0m caller_scope([33m"[0m[33manalyze_turn_for_session_context[0m[33m"[0m):         [31m│[0m
[31m│[0m [31m❱ [0m121 [2m│   │   │   [0mresult = [94mawait[0m LLMGateway.acreate_structured_output(       [31m│[0m
[31m│[0m   [2m122 [0m[2m│   │   │   │   [0mtext_input=text_input,                                 [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   │   │   [0msystem_prompt=system_prompt,                           [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   │   │   [0mresponse_model=SessionTurnAnalysis,                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:103 in _capture_llm_call_after        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m100 [0m[2;33m│   [0m[33mfrom the call is re-raised unchanged after it is recorded.[0m         [31m│[0m
[31m│[0m   [2m101 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m102 [0m[2m│   [0m[94mif[0m [95mnot[0m capture_enabled():                                          [31m│[0m
[31m│[0m [31m❱ [0m103 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m coro[0m                                              [31m│[0m
[31m│[0m   [2m104 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m105 [0m[2m│   [0mmodel = get_llm_context_config().llm_model                         [31m│[0m
[31m│[0m   [2m106 [0m[2m│   [0mstarted_at = datetime.now(timezone.utc)                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:166 in _fail_fast_on_quota            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m163 [0m[2;33m│   [0m[33mpaths the same 402.[0m                                                [31m│[0m
[31m│[0m   [2m164 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m165 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m166 [2m│   │   [0m[94mreturn[0m [94mawait[0m coro                                              [31m│[0m
[31m│[0m   [2m167 [0m[2m│   [0m[1;4;94mexcept[0m[1;4m [0m[1;4;96mException[0m[1;4m [0m[1;4;94mas[0m[1;4m error:[0m                                         [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[1;4mraise_if_budget_exhausted(error)[0m                               [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0m[1;4mraise_if_quota_error(error)[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:67 in _record_session_usage_after     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 64 [0m[2;33m│   [0m[33many active session tracker. Failures never propagate — usage[0m       [31m│[0m
[31m│[0m   [2m 65 [0m[2;33m│   [0m[33maccounting is strictly auxiliary.[0m                                  [31m│[0m
[31m│[0m   [2m 66 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m [31m❱ [0m 67 [2m│   [0mresult = [1;4;94mawait[0m[1;4m coro[0m                                                [31m│[0m
[31m│[0m   [2m 68 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m   [2m 69 [0m[2m│   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96msession_lifecycle[0m[4;96m.[0m[4;96musage_tracking[0m[90m [0m[94mimport[0m re [31m│[0m
[31m│[0m   [2m 70 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/modules/observability/[0m[1mget_observe.py[0m:157 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m154 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96mobservability[0m[4;96m.[0m[4;96mtrace_context[0m[90m [0m[94mim[0m [31m│[0m
[31m│[0m       is_tracing_enabled                                                     [31m│[0m
[31m│[0m   [2m155 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m156 [0m[2m│   │   │   │   │   [0m[94mif[0m [95mnot[0m is_tracing_enabled():                       [31m│[0m
[31m│[0m [31m❱ [0m157 [2m│   │   │   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m wrapped(*args, **kwargs)[0m          [31m│[0m
[31m│[0m   [2m158 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m159 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mopentelemetry[0m[4;96m.[0m[4;96mtrace[0m[90m [0m[94mimport[0m SpanKind           [31m│[0m
[31m│[0m   [2m160 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:232 in async_wrapped                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m229 [0m[2m│   │   │   [0mstats.clear()                                              [31m│[0m
[31m│[0m   [2m230 [0m[2m│   │   │   [0mcopy._local.statistics = stats  [2m# noqa: SLF001[0m             [31m│[0m
[31m│[0m   [2m231 [0m[2m│   │   │   [0m[96mself[0m._local.statistics = stats                             [31m│[0m
[31m│[0m [31m❱ [0m232 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m copy(fn, *args, **kwargs)[0m  [2m# type: ignore[typ[0m [31m│[0m
[31m│[0m   [2m233 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m234 [0m[2m│   │   [0m[2m# Preserve attributes[0m                                          [31m│[0m
[31m│[0m   [2m235 [0m[2m│   │   [0masync_wrapped.retry = [96mself[0m  [2m# type: ignore[attr-defined][0m       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:126 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   [0mretry_state = RetryCallState(retry_object=[96mself[0m, fn=fn, args=ar [31m│[0m
[31m│[0m   [2m125 [0m[2m│   │   [0m[94mwhile[0m [94mTrue[0m:                                                    [31m│[0m
[31m│[0m [31m❱ [0m126 [2m│   │   │   [0mdo = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m.iter(retry_state=retry_state)[0m              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:171 in iter                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[96mself[0m._begin_iter(retry_state)                                  [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0mresult = [94mNone[0m                                                  [31m│[0m
[31m│[0m   [2m170 [0m[2m│   │   [0m[94mfor[0m action [95min[0m [96mself[0m.iter_state.actions:                         [31m│[0m
[31m│[0m [31m❱ [0m171 [2m│   │   │   [0mresult = [1;4;94mawait[0m[1;4m action(retry_state)[0m                         [31m│[0m
[31m│[0m   [2m172 [0m[2m│   │   [0m[94mreturn[0m result                                                  [31m│[0m
[31m│[0m   [2m173 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m174 [0m[2m│   [0m[1;95m@override[0m                                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m_utils.py[0m:130 in inner                                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   [0m[94mreturn[0m call                                                    [31m│[0m
[31m│[0m   [2m128 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92minner[0m(*args: typing.Any, **kwargs: typing.Any) -> typing [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   [0m[94mreturn[0m [1;4mcall(*args, **kwargs)[0m                                   [31m│[0m
[31m│[0m   [2m131 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m132 [0m[2m│   [0m[94mreturn[0m inner                                                       [31m│[0m
[31m│[0m   [2m133 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m__init__.py[0m:462 in <lambda>                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m459 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m460 [0m[2m│   [0m[94mdef[0m[90m [0m[92m_post_retry_check_actions[0m([96mself[0m, retry_state: [33m"[0m[33mRetryCallState[0m[33m"[0m) [31m│[0m
[31m│[0m   [2m461 [0m[2m│   │   [0m[94mif[0m [95mnot[0m ([96mself[0m.iter_state.is_explicit_retry [95mor[0m [96mself[0m.iter_state.r [31m│[0m
[31m│[0m [31m❱ [0m462 [2m│   │   │   [0m[96mself[0m._add_action_func([94mlambda[0m rs: [1;4mrs.outcome.result()[0m)      [31m│[0m
[31m│[0m   [2m463 [0m[2m│   │   │   [0m[94mreturn[0m                                                     [31m│[0m
[31m│[0m   [2m464 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m465 [0m[2m│   │   [0m[94mif[0m [96mself[0m.after [95mis[0m [95mnot[0m [94mNone[0m:                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:449 in result                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   │   [0m[94mif[0m [96mself[0m._state [95min[0m [CANCELLED, CANCELLED_AND_NOTIFIED]: [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   │   │   [0m[94mraise[0m CancelledError()                             [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   │   [0m[94melif[0m [96mself[0m._state == FINISHED:                          [31m│[0m
[31m│[0m [31m❱ [0m449 [2m│   │   │   │   │   [0m[94mreturn[0m [96mself[0m.__get_result()                         [31m│[0m
[31m│[0m   [2m450 [0m[2m│   │   │   │   [0m                                                       [31m│[0m
[31m│[0m   [2m451 [0m[2m│   │   │   │   [0m[96mself[0m._condition.wait(timeout)                          [31m│[0m
[31m│[0m   [2m452 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:401 in __get_result          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m398 [0m[2m│   [0m[94mdef[0m[90m [0m[92m__get_result[0m([96mself[0m):                                            [31m│[0m
[31m│[0m   [2m399 [0m[2m│   │   [0m[94mif[0m [96mself[0m._exception:                                            [31m│[0m
[31m│[0m   [2m400 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m401 [2m│   │   │   │   [0m[94mraise[0m [96mself[0m._exception                                  [31m│[0m
[31m│[0m   [2m402 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m403 [0m[2m│   │   │   │   [0m[2m# Break a reference cycle with the exception in self._[0m [31m│[0m
[31m│[0m   [2m404 [0m[2m│   │   │   │   [0m[1;4;96mself[0m = [94mNone[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:130 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   │   │   │   │   [0mresult = [94mawait[0m fn(*args, **kwargs)             [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   │   │   │   [0m[94melse[0m:                                              [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   │   │   │   │   [0mresult = fn(*args, **kwargs)                   [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:547 in acreate_structured_output                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m544 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m545 [0m[2m│   │   [0mstructured_model = cast([96mtype[0m[BaseModel], response_model)       [31m│[0m
[31m│[0m   [2m546 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m [31m❱ [0m547 [2m│   │   │   [0mresult = [94mawait[0m [96mself[0m._acreate_structured(                   [31m│[0m
[31m│[0m   [2m548 [0m[2m│   │   │   │   [0mtext_input,                                            [31m│[0m
[31m│[0m   [2m549 [0m[2m│   │   │   │   [0msystem_prompt,                                         [31m│[0m
[31m│[0m   [2m550 [0m[2m│   │   │   │   [0mstructured_model,                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:485 in _acreate_structured                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m482 [0m[2m│   │   │   │   │   │   │   [0mresponse_model.[91m__name__[0m,                   [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   │   │   [0merror,                                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   │   [0m)                                              [31m│[0m
[31m│[0m [31m❱ [0m485 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._acreate_json_fallback([0m                      [31m│[0m
[31m│[0m   [2m486 [0m[2m│   │   │   [0m[1;4mtext_input,[0m                                                [31m│[0m
[31m│[0m   [2m487 [0m[2m│   │   │   [0m[1;4msystem_prompt,[0m                                             [31m│[0m
[31m│[0m   [2m488 [0m[2m│   │   │   [0m[1;4mresponse_model,[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:379 in _acreate_json_fallback                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m376 [0m[2m│   │   │   │   [0m)                                                      [31m│[0m
[31m│[0m   [2m377 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m378 [0m[2m│   │   │   [0m[94masync[0m [94mwith[0m llm_rate_limiter_context_manager():             [31m│[0m
[31m│[0m [31m❱ [0m379 [2m│   │   │   │   [0mresponse = [1;4;94mawait[0m[1;4m litellm.acompletion([0m                  [31m│[0m
[31m│[0m   [2m380 [0m[2m│   │   │   │   │   [0m[1;4mmodel=model,[0m                                       [31m│[0m
[31m│[0m   [2m381 [0m[2m│   │   │   │   │   [0m[1;4mmessages=[[0m                                         [31m│[0m
[31m│[0m   [2m382 [0m[2m│   │   │   │   │   │   [0m[1;4m{[0m[1;4;33m"[0m[1;4;33mrole[0m[1;4;33m"[0m[1;4m: [0m[1;4;33m"[0m[1;4;33msystem[0m[1;4;33m"[0m[1;4m, [0m[1;4;33m"[0m[1;4;33mcontent[0m[1;4;33m"[0m[1;4m: augmented_system[0m [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/chat_completions/[0m[1mdispatch.py[0m:130 in acompletion                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m                                                                       [31m│[0m
[31m│[0m   [2m128 [0m[94masync[0m [94mdef[0m[90m [0m[92macompletion[0m(*args: [96mobject[0m, **kwargs: [96mobject[0m) -> ChatResult:  [31m│[0m
[31m│[0m       [2mpreserve the public call shape[0m                                         [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0mpython: Final = _PYTHON_ACOMPLETION                                [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m _ADISPATCH.arun([0m                                      [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   [0m[1;4margs,[0m                                                          [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   [0m[1;4m_FLAG.dropped(kwargs),[0m                                         [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   [0m[1;4mpython=python,[0m                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/rust_bridge/[0m[1mdispatch.py[0m:108 in arun                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m105 [0m[2m│   │   │   │   [0mrules=selected_rules,                                  [31m│[0m
[31m│[0m   [2m106 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m107 [0m[2m│   │   [0m[94mif[0m [95mnot[0m catalog.rust_might_handle([96mself[0m.route, selected_rules):  [31m│[0m
[31m│[0m [31m❱ [0m108 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m python(*args, **kwargs)[0m                       [31m│[0m
[31m│[0m   [2m109 [0m[2m│   │   [0mrequest: Final = [96mself[0m.request(args, kwargs)                    [31m│[0m
[31m│[0m   [2m110 [0m[2m│   │   [0m[94mif[0m request [95mis[0m [94mNone[0m:                                            [31m│[0m
[31m│[0m   [2m111 [0m[2m│   │   │   [0m[94mreturn[0m [94mawait[0m python(*args, **kwargs)                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mutils.py[0m:2891 in wrapper_async                                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 2888 [0m[2m│   │   │   │   [0m[94melse[0m kwargs                                          [31m│[0m
[31m│[0m   [2m 2889 [0m[2m│   │   │   [0m)                                                        [31m│[0m
[31m│[0m   [2m 2890 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 2891 [2m│   │   │   │   [0mresult = [94mawait[0m original_function(*args, **call_kwarg [31m│[0m
[31m│[0m   [2m 2892 [0m[2m│   │   │   [0m[94mexcept[0m [96mException[0m [94mas[0m deployment_error:                    [31m│[0m
[31m│[0m   [2m 2893 [0m[2m│   │   │   │   [0m_deployment_call_end_time = datetime.datetime.now()  [31m│[0m
[31m│[0m         [2mmatches the naive datetimes this whole function already times start_[0m [31m│[0m
[31m│[0m   [2m 2894 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1044 in acompletion                                           [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1041 [0m[2m│   │   │   │   [0mresponse = _model_response_from_cached_dict(init_res [31m│[0m
[31m│[0m   [2m 1042 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1043 [0m[2m│   │   [0m[94melif[0m asyncio.iscoroutine(init_response):                     [31m│[0m
[31m│[0m [31m❱ [0m 1044 [2m│   │   │   [0mresponse = [94mawait[0m _resolve_dispatched_chat_response(init_ [31m│[0m
[31m│[0m   [2m 1045 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1046 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1047 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1114 in _resolve_dispatched_chat_response                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1111 [0m[94masync[0m [94mdef[0m[90m [0m[92m_resolve_dispatched_chat_response[0m(                         [31m│[0m
[31m│[0m   [2m 1112 [0m[2m│   [0mpending: Coroutine[[96mobject[0m, [96mobject[0m, ModelResponse | CustomStreamW [31m│[0m
[31m│[0m   [2m 1113 [0m) -> ModelResponse | CustomStreamWrapper:                            [31m│[0m
[31m│[0m [31m❱ [0m 1114 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m pending[0m                                             [31m│[0m
[31m│[0m   [2m 1115 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1116 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1117 [0m[94mdef[0m[90m [0m[92m_model_response_from_cached_dict[0m(cached_response_dict: Mapping[[96ms[0m [31m│[0m
[31m│[0m         ModelResponse:                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1356 in transform_then_dispatch [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1353 [0m[2m│   │   │   │   │   [0m[94mif[0m [96misinstance[0m(provider_config, SignsRequestsWith [31m│[0m
[31m│[0m   [2m 1354 [0m[2m│   │   │   │   │   [0m[94melse[0m asyncio.to_thread(sign_and_log, transformed [31m│[0m
[31m│[0m   [2m 1355 [0m[2m│   │   │   │   [0m)                                                    [31m│[0m
[31m│[0m [31m❱ [0m 1356 [2m│   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m dispatch_async(*signed_request)[0m         [31m│[0m
[31m│[0m   [2m 1357 [0m[2m│   │   │   [0m                                                         [31m│[0m
[31m│[0m   [2m 1358 [0m[2m│   │   │   [0m[94mreturn[0m transform_then_dispatch()                         [31m│[0m
[31m│[0m   [2m 1359 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1148 in async_completion        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1145 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1146 [0m[2m│   │   │   [0masync_httpx_client = client                              [31m│[0m
[31m│[0m   [2m 1147 [0m[2m│   │   [0m                                                             [31m│[0m
[31m│[0m [31m❱ [0m 1148 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._make_common_async_call([0m        [31m│[0m
[31m│[0m   [2m 1149 [0m[2m│   │   │   [0m[1;4masync_httpx_client=async_httpx_client,[0m                   [31m│[0m
[31m│[0m   [2m 1150 [0m[2m│   │   │   [0m[1;4mprovider_config=provider_config,[0m                         [31m│[0m
[31m│[0m   [2m 1151 [0m[2m│   │   │   [0m[1;4mapi_base=api_base,[0m                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1034 in _make_common_async_call [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1031 [0m[2m│   │   [0mresponse: httpx.Response | [94mNone[0m = [94mNone[0m                       [31m│[0m
[31m│[0m   [2m 1032 [0m[2m│   │   [0m[94mfor[0m i [95min[0m [96mrange[0m([96mmax[0m(max_retry_on_unprocessable_entity_error,  [31m│[0m
[31m│[0m   [2m 1033 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 1034 [2m│   │   │   │   [0mresponse = [94mawait[0m async_httpx_client.post(            [31m│[0m
[31m│[0m   [2m 1035 [0m[2m│   │   │   │   │   [0murl=api_base,                                    [31m│[0m
[31m│[0m   [2m 1036 [0m[2m│   │   │   │   │   [0mheaders=headers,                                 [31m│[0m
[31m│[0m   [2m 1037 [0m[2m│   │   │   │   │   [0mdata=(signed_json_body [94mif[0m signed_json_body [95mis[0m [95mno[0m [31m│[0m
[31m│[0m         json.dumps(data)),                                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/litellm_core_utils/[0m[1mlogging_utils.py[0m:414 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m411 [0m[2m│   │   │   [0mparent_otel_span: Final =                                  [31m│[0m
[31m│[0m       _get_parent_otel_span_from_logging_obj(logging_obj)                    [31m│[0m
[31m│[0m   [2m412 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m413 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m414 [2m│   │   │   │   [0mresult: Final = [94mawait[0m func(*args, **kwargs)            [31m│[0m
[31m│[0m   [2m415 [0m[2m│   │   │   │   [0m[94mreturn[0m result                                          [31m│[0m
[31m│[0m   [2m416 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m417 [0m[2m│   │   │   │   [0mend_time: Final = datetime.now()                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mhttp_handler.py[0m:1093 in post                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1090 [0m[2m│   │   │   │   [0mfiles=files,                                          [31m│[0m
[31m│[0m   [2m1091 [0m[2m│   │   │   │   [0mcontent=request_content,                              [31m│[0m
[31m│[0m   [2m1092 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m [31m❱ [0m1093 [2m│   │   │   [0mresponse: Final = [94mawait[0m [96mself[0m.client.send(req, stream=stre [31m│[0m
[31m│[0m   [2m1094 [0m[2m│   │   │   [0m[94mif[0m stream:                                                [31m│[0m
[31m│[0m   [2m1095 [0m[2m│   │   │   │   [0manchor_handler_to(response, [96mself[0m)                     [31m│[0m
[31m│[0m   [2m1096 [0m[2m│   │   │   [0mresponse.raise_for_status()                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1629 in send                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1626 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1627 [0m[2m│   │   [0mauth = [96mself[0m._build_request_auth(request, auth)                [31m│[0m
[31m│[0m   [2m1628 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m [31m❱ [0m1629 [2m│   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_handling_auth([0m                    [31m│[0m
[31m│[0m   [2m1630 [0m[2m│   │   │   [0m[1;4mrequest,[0m                                                  [31m│[0m
[31m│[0m   [2m1631 [0m[2m│   │   │   [0m[1;4mauth=auth,[0m                                                [31m│[0m
[31m│[0m   [2m1632 [0m[2m│   │   │   [0m[1;4mfollow_redirects=follow_redirects,[0m                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1657 in _send_handling_auth                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1654 [0m[2m│   │   │   [0mrequest = [94mawait[0m auth_flow.[92m__anext__[0m()                     [31m│[0m
[31m│[0m   [2m1655 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m   [2m1656 [0m[2m│   │   │   [0m[94mwhile[0m [94mTrue[0m:                                               [31m│[0m
[31m│[0m [31m❱ [0m1657 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._send_handling_redirects(       [31m│[0m
[31m│[0m   [2m1658 [0m[2m│   │   │   │   │   [0mrequest,                                          [31m│[0m
[31m│[0m   [2m1659 [0m[2m│   │   │   │   │   [0mfollow_redirects=follow_redirects,                [31m│[0m
[31m│[0m   [2m1660 [0m[2m│   │   │   │   │   [0mhistory=history,                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1694 in _send_handling_redirects                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1691 [0m[2m│   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mrequest[0m[33m"[0m]:                 [31m│[0m
[31m│[0m   [2m1692 [0m[2m│   │   │   │   [0m[94mawait[0m hook(request)                                   [31m│[0m
[31m│[0m   [2m1693 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m [31m❱ [0m1694 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_single_request(request)[0m       [31m│[0m
[31m│[0m   [2m1695 [0m[2m│   │   │   [0m[94mtry[0m:                                                      [31m│[0m
[31m│[0m   [2m1696 [0m[2m│   │   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mresponse[0m[33m"[0m]:            [31m│[0m
[31m│[0m   [2m1697 [0m[2m│   │   │   │   │   [0m[94mawait[0m hook(response)                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1730 in _send_single_request                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1727 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m   [2m1728 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1729 [0m[2m│   │   [0m[94mwith[0m request_context(request=request):                        [31m│[0m
[31m│[0m [31m❱ [0m1730 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m transport.handle_async_request(request)[0m  [31m│[0m
[31m│[0m   [2m1731 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1732 [0m[2m│   │   [0m[94massert[0m [96misinstance[0m(response.stream, AsyncByteStream)           [31m│[0m
[31m│[0m   [2m1733 [0m[2m│   │   [0mresponse.request = request                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:482 in handle_async_request    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m479 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m480 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m   [2m481 [0m[2m│   │   │   [0m[94mwith[0m map_aiohttp_exceptions():                             [31m│[0m
[31m│[0m [31m❱ [0m482 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._make_aiohttp_request(           [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   [0mclient_session=client_session,                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   [0mrequest=request,                                   [31m│[0m
[31m│[0m   [2m485 [0m[2m│   │   │   │   │   [0mtimeout=timeout,                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:445 in _make_aiohttp_request   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m442 [0m[2m│   │   [0m[2m# not a valid value for aiohttp's ssl parameter).[0m              [31m│[0m
[31m│[0m   [2m443 [0m[2m│   │   [0mssl_option: Final[AiohttpSslRequestOption] = _NO_SSL_OVERRIDE  [31m│[0m
[31m│[0m       [94mNone[0m [94melse[0m {[33m"[0m[33mssl[0m[33m"[0m: ssl_verify}                                          [31m│[0m
[31m│[0m   [2m444 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m [31m❱ [0m445 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m client_session.request([0m                [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   [0m[1;4mmethod=request.method,[0m                                     [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   [0m[1;4murl=YarlURL([0m[1;4;96mstr[0m[1;4m(request.url), encoded=[0m[1;4;94mTrue[0m[1;4m),[0m               [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   [0m[1;4mheaders=request.headers,[0m                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:1756 in __aenter__                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1753 [0m[2m│   │   [0m[94mreturn[0m [96mself[0m.[92m__await__[0m()                                       [31m│[0m
[31m│[0m   [2m1754 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1755 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aenter__[0m([96mself[0m) -> _RetType_co:                        [31m│[0m
[31m│[0m [31m❱ [0m1756 [2m│   │   [0m[96mself[0m._resp: _RetType_co = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._coro[0m                    [31m│[0m
[31m│[0m   [2m1757 [0m[2m│   │   [0m[94mreturn[0m [94mawait[0m [96mself[0m._resp.[92m__aenter__[0m()  [2m# type: ignore[return-v[0m [31m│[0m
[31m│[0m   [2m1758 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1759 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aexit__[0m(                                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:900 in _request                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 897 [0m[2m│   │   │   │   │   │   [0mhandler = _connect_and_send_request           [31m│[0m
[31m│[0m   [2m 898 [0m[2m│   │   │   │   │   [0m                                                  [31m│[0m
[31m│[0m   [2m 899 [0m[2m│   │   │   │   │   [0m[94mtry[0m:                                              [31m│[0m
[31m│[0m [31m❱ [0m 900 [2m│   │   │   │   │   │   [0mresp = [94mawait[0m handler(req)                     [31m│[0m
[31m│[0m   [2m 901 [0m[2m│   │   │   │   │   [0m[2m# Client connector errors should not be retried[0m   [31m│[0m
[31m│[0m   [2m 902 [0m[2m│   │   │   │   │   [0m[94mexcept[0m (                                          [31m│[0m
[31m│[0m   [2m 903 [0m[2m│   │   │   │   │   │   [0mConnectionTimeoutError,                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:878 in _connect_and_send_request                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 875 [0m[2m│   │   │   │   │   │   [0m[94mtry[0m:                                          [31m│[0m
[31m│[0m   [2m 876 [0m[2m│   │   │   │   │   │   │   [0mresp = [94mawait[0m req.send(conn)               [31m│[0m
[31m│[0m   [2m 877 [0m[2m│   │   │   │   │   │   │   [0m[94mtry[0m:                                      [31m│[0m
[31m│[0m [31m❱ [0m 878 [2m│   │   │   │   │   │   │   │   [0m[94mawait[0m resp.start(conn)                [31m│[0m
[31m│[0m   [2m 879 [0m[2m│   │   │   │   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                     [31m│[0m
[31m│[0m   [2m 880 [0m[2m│   │   │   │   │   │   │   │   [0mresp.close()                          [31m│[0m
[31m│[0m   [2m 881 [0m[2m│   │   │   │   │   │   │   │   [0m[94mraise[0m                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient_reqrep.py[0m:745 in start                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 742 [0m[2m│   │   │   │   [0m[2m# read response[0m                                       [31m│[0m
[31m│[0m   [2m 743 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                  [31m│[0m
[31m│[0m   [2m 744 [0m[2m│   │   │   │   │   [0mprotocol = [96mself[0m._protocol                         [31m│[0m
[31m│[0m [31m❱ [0m 745 [2m│   │   │   │   │   [0mmessage, payload = [94mawait[0m protocol.read()  [2m# type:[0m [31m│[0m
[31m│[0m   [2m 746 [0m[2m│   │   │   │   [0m[1;4;94mexcept[0m[1;4m http.HttpProcessingError [0m[1;4;94mas[0m[1;4m exc:[0m               [31m│[0m
[31m│[0m   [2m 747 [0m[2m│   │   │   │   │   [0m[1;4;94mraise[0m[1;4m ClientResponseError([0m                        [31m│[0m
[31m│[0m   [2m 748 [0m[2m│   │   │   │   │   │   [0m[1;4;96mself[0m[1;4m.request_info,[0m                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mstreams.py[0m:716 in read                                                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m713 [0m[2m│   │   │   [0m[94massert[0m [95mnot[0m [96mself[0m._waiter                                    [31m│[0m
[31m│[0m   [2m714 [0m[2m│   │   │   [0m[96mself[0m._waiter = [96mself[0m._loop.create_future()                  [31m│[0m
[31m│[0m   [2m715 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m716 [2m│   │   │   │   [0m[94mawait[0m [96mself[0m._waiter                                     [31m│[0m
[31m│[0m   [2m717 [0m[2m│   │   │   [0m[94mexcept[0m (asyncio.CancelledError, asyncio.TimeoutError):     [31m│[0m
[31m│[0m   [2m718 [0m[2m│   │   │   │   [0m[96mself[0m._waiter = [94mNone[0m                                    [31m│[0m
[31m│[0m   [2m719 [0m[2m│   │   │   │   [0m[1;4;94mraise[0m                                                  [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mCancelledError[0m

[3mThe above exception was the direct cause of the following exception:[0m

[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1msession_concurrent_turn.py[0m:182 in analyze_turn  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m179 [0m[2;33m│   [0m[33mto keep the generated answer or store an acknowledgement instead.[0m  [31m│[0m
[31m│[0m   [2m180 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m181 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m182 [2m│   │   [0m[94mreturn[0m [94mawait[0m asyncio.wait_for(                                 [31m│[0m
[31m│[0m   [2m183 [0m[2m│   │   │   [0manalyze_turn_for_session_context(                          [31m│[0m
[31m│[0m   [2m184 [0m[2m│   │   │   │   [0msnapshot.raw_message,                                  [31m│[0m
[31m│[0m   [2m185 [0m[2m│   │   │   │   [0mprevious_question=snapshot.previous_question,          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:519 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 516 [0m[2m│   │   [0m[94mexcept[0m exceptions.CancelledError [94mas[0m exc:                      [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m [31m❱ [0m 519 [2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m   [2m 520 [0m[2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtimeouts.py[0m:115 in __aexit__                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m112 [0m[2m│   │   │   [0m[94mif[0m [96mself[0m._task.uncancel() <= [96mself[0m._cancelling [95mand[0m exc_type  [31m│[0m
[31m│[0m       exceptions.CancelledError:                                             [31m│[0m
[31m│[0m   [2m113 [0m[2m│   │   │   │   [0m[2m# Since there are no new cancel requests, we're[0m        [31m│[0m
[31m│[0m   [2m114 [0m[2m│   │   │   │   [0m[2m# handling this.[0m                                       [31m│[0m
[31m│[0m [31m❱ [0m115 [2m│   │   │   │   [0m[1;4;94mraise[0m[1;4m [0m[1;4;96mTimeoutError[0m[1;4m [0m[1;4;94mfrom[0m[1;4;90m [0m[1;4;96mexc_val[0m                        [31m│[0m
[31m│[0m   [2m116 [0m[2m│   │   [0m[94melif[0m [96mself[0m._state [95mis[0m _State.ENTERED:                            [31m│[0m
[31m│[0m   [2m117 [0m[2m│   │   │   [0m[96mself[0m._state = _State.EXITED                                [31m│[0m
[31m│[0m   [2m118 [0m                                                                       [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mTimeoutError[0m


[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:520 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m 519 [0m[2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m [31m❱ [0m 520 [2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m   [2m 523 [0m[2;90m│   [0m[33m"""Internal helper for wait().[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1mfeedback_detection.py[0m:121 in                    [31m│[0m
[31m│[0m analyze_turn_for_session_context                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m118 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m119 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m120 [0m[2m│   │   [0m[94mwith[0m caller_scope([33m"[0m[33manalyze_turn_for_session_context[0m[33m"[0m):         [31m│[0m
[31m│[0m [31m❱ [0m121 [2m│   │   │   [0mresult = [94mawait[0m LLMGateway.acreate_structured_output(       [31m│[0m
[31m│[0m   [2m122 [0m[2m│   │   │   │   [0mtext_input=text_input,                                 [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   │   │   [0msystem_prompt=system_prompt,                           [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   │   │   [0mresponse_model=SessionTurnAnalysis,                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:103 in _capture_llm_call_after        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m100 [0m[2;33m│   [0m[33mfrom the call is re-raised unchanged after it is recorded.[0m         [31m│[0m
[31m│[0m   [2m101 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m102 [0m[2m│   [0m[94mif[0m [95mnot[0m capture_enabled():                                          [31m│[0m
[31m│[0m [31m❱ [0m103 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m coro[0m                                              [31m│[0m
[31m│[0m   [2m104 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m105 [0m[2m│   [0mmodel = get_llm_context_config().llm_model                         [31m│[0m
[31m│[0m   [2m106 [0m[2m│   [0mstarted_at = datetime.now(timezone.utc)                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:166 in _fail_fast_on_quota            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m163 [0m[2;33m│   [0m[33mpaths the same 402.[0m                                                [31m│[0m
[31m│[0m   [2m164 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m165 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m166 [2m│   │   [0m[94mreturn[0m [94mawait[0m coro                                              [31m│[0m
[31m│[0m   [2m167 [0m[2m│   [0m[1;4;94mexcept[0m[1;4m [0m[1;4;96mException[0m[1;4m [0m[1;4;94mas[0m[1;4m error:[0m                                         [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[1;4mraise_if_budget_exhausted(error)[0m                               [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0m[1;4mraise_if_quota_error(error)[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:67 in _record_session_usage_after     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 64 [0m[2;33m│   [0m[33many active session tracker. Failures never propagate — usage[0m       [31m│[0m
[31m│[0m   [2m 65 [0m[2;33m│   [0m[33maccounting is strictly auxiliary.[0m                                  [31m│[0m
[31m│[0m   [2m 66 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m [31m❱ [0m 67 [2m│   [0mresult = [1;4;94mawait[0m[1;4m coro[0m                                                [31m│[0m
[31m│[0m   [2m 68 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m   [2m 69 [0m[2m│   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96msession_lifecycle[0m[4;96m.[0m[4;96musage_tracking[0m[90m [0m[94mimport[0m re [31m│[0m
[31m│[0m   [2m 70 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/modules/observability/[0m[1mget_observe.py[0m:157 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m154 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96mobservability[0m[4;96m.[0m[4;96mtrace_context[0m[90m [0m[94mim[0m [31m│[0m
[31m│[0m       is_tracing_enabled                                                     [31m│[0m
[31m│[0m   [2m155 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m156 [0m[2m│   │   │   │   │   [0m[94mif[0m [95mnot[0m is_tracing_enabled():                       [31m│[0m
[31m│[0m [31m❱ [0m157 [2m│   │   │   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m wrapped(*args, **kwargs)[0m          [31m│[0m
[31m│[0m   [2m158 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m159 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mopentelemetry[0m[4;96m.[0m[4;96mtrace[0m[90m [0m[94mimport[0m SpanKind           [31m│[0m
[31m│[0m   [2m160 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:232 in async_wrapped                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m229 [0m[2m│   │   │   [0mstats.clear()                                              [31m│[0m
[31m│[0m   [2m230 [0m[2m│   │   │   [0mcopy._local.statistics = stats  [2m# noqa: SLF001[0m             [31m│[0m
[31m│[0m   [2m231 [0m[2m│   │   │   [0m[96mself[0m._local.statistics = stats                             [31m│[0m
[31m│[0m [31m❱ [0m232 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m copy(fn, *args, **kwargs)[0m  [2m# type: ignore[typ[0m [31m│[0m
[31m│[0m   [2m233 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m234 [0m[2m│   │   [0m[2m# Preserve attributes[0m                                          [31m│[0m
[31m│[0m   [2m235 [0m[2m│   │   [0masync_wrapped.retry = [96mself[0m  [2m# type: ignore[attr-defined][0m       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:126 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   [0mretry_state = RetryCallState(retry_object=[96mself[0m, fn=fn, args=ar [31m│[0m
[31m│[0m   [2m125 [0m[2m│   │   [0m[94mwhile[0m [94mTrue[0m:                                                    [31m│[0m
[31m│[0m [31m❱ [0m126 [2m│   │   │   [0mdo = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m.iter(retry_state=retry_state)[0m              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:171 in iter                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[96mself[0m._begin_iter(retry_state)                                  [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0mresult = [94mNone[0m                                                  [31m│[0m
[31m│[0m   [2m170 [0m[2m│   │   [0m[94mfor[0m action [95min[0m [96mself[0m.iter_state.actions:                         [31m│[0m
[31m│[0m [31m❱ [0m171 [2m│   │   │   [0mresult = [1;4;94mawait[0m[1;4m action(retry_state)[0m                         [31m│[0m
[31m│[0m   [2m172 [0m[2m│   │   [0m[94mreturn[0m result                                                  [31m│[0m
[31m│[0m   [2m173 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m174 [0m[2m│   [0m[1;95m@override[0m                                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m_utils.py[0m:130 in inner                                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   [0m[94mreturn[0m call                                                    [31m│[0m
[31m│[0m   [2m128 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92minner[0m(*args: typing.Any, **kwargs: typing.Any) -> typing [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   [0m[94mreturn[0m [1;4mcall(*args, **kwargs)[0m                                   [31m│[0m
[31m│[0m   [2m131 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m132 [0m[2m│   [0m[94mreturn[0m inner                                                       [31m│[0m
[31m│[0m   [2m133 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m__init__.py[0m:462 in <lambda>                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m459 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m460 [0m[2m│   [0m[94mdef[0m[90m [0m[92m_post_retry_check_actions[0m([96mself[0m, retry_state: [33m"[0m[33mRetryCallState[0m[33m"[0m) [31m│[0m
[31m│[0m   [2m461 [0m[2m│   │   [0m[94mif[0m [95mnot[0m ([96mself[0m.iter_state.is_explicit_retry [95mor[0m [96mself[0m.iter_state.r [31m│[0m
[31m│[0m [31m❱ [0m462 [2m│   │   │   [0m[96mself[0m._add_action_func([94mlambda[0m rs: [1;4mrs.outcome.result()[0m)      [31m│[0m
[31m│[0m   [2m463 [0m[2m│   │   │   [0m[94mreturn[0m                                                     [31m│[0m
[31m│[0m   [2m464 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m465 [0m[2m│   │   [0m[94mif[0m [96mself[0m.after [95mis[0m [95mnot[0m [94mNone[0m:                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:449 in result                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   │   [0m[94mif[0m [96mself[0m._state [95min[0m [CANCELLED, CANCELLED_AND_NOTIFIED]: [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   │   │   [0m[94mraise[0m CancelledError()                             [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   │   [0m[94melif[0m [96mself[0m._state == FINISHED:                          [31m│[0m
[31m│[0m [31m❱ [0m449 [2m│   │   │   │   │   [0m[94mreturn[0m [96mself[0m.__get_result()                         [31m│[0m
[31m│[0m   [2m450 [0m[2m│   │   │   │   [0m                                                       [31m│[0m
[31m│[0m   [2m451 [0m[2m│   │   │   │   [0m[96mself[0m._condition.wait(timeout)                          [31m│[0m
[31m│[0m   [2m452 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:401 in __get_result          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m398 [0m[2m│   [0m[94mdef[0m[90m [0m[92m__get_result[0m([96mself[0m):                                            [31m│[0m
[31m│[0m   [2m399 [0m[2m│   │   [0m[94mif[0m [96mself[0m._exception:                                            [31m│[0m
[31m│[0m   [2m400 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m401 [2m│   │   │   │   [0m[94mraise[0m [96mself[0m._exception                                  [31m│[0m
[31m│[0m   [2m402 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m403 [0m[2m│   │   │   │   [0m[2m# Break a reference cycle with the exception in self._[0m [31m│[0m
[31m│[0m   [2m404 [0m[2m│   │   │   │   [0m[1;4;96mself[0m = [94mNone[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:130 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   │   │   │   │   [0mresult = [94mawait[0m fn(*args, **kwargs)             [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   │   │   │   [0m[94melse[0m:                                              [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   │   │   │   │   [0mresult = fn(*args, **kwargs)                   [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:547 in acreate_structured_output                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m544 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m545 [0m[2m│   │   [0mstructured_model = cast([96mtype[0m[BaseModel], response_model)       [31m│[0m
[31m│[0m   [2m546 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m [31m❱ [0m547 [2m│   │   │   [0mresult = [94mawait[0m [96mself[0m._acreate_structured(                   [31m│[0m
[31m│[0m   [2m548 [0m[2m│   │   │   │   [0mtext_input,                                            [31m│[0m
[31m│[0m   [2m549 [0m[2m│   │   │   │   [0msystem_prompt,                                         [31m│[0m
[31m│[0m   [2m550 [0m[2m│   │   │   │   [0mstructured_model,                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:485 in _acreate_structured                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m482 [0m[2m│   │   │   │   │   │   │   [0mresponse_model.[91m__name__[0m,                   [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   │   │   [0merror,                                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   │   [0m)                                              [31m│[0m
[31m│[0m [31m❱ [0m485 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._acreate_json_fallback([0m                      [31m│[0m
[31m│[0m   [2m486 [0m[2m│   │   │   [0m[1;4mtext_input,[0m                                                [31m│[0m
[31m│[0m   [2m487 [0m[2m│   │   │   [0m[1;4msystem_prompt,[0m                                             [31m│[0m
[31m│[0m   [2m488 [0m[2m│   │   │   [0m[1;4mresponse_model,[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:379 in _acreate_json_fallback                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m376 [0m[2m│   │   │   │   [0m)                                                      [31m│[0m
[31m│[0m   [2m377 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m378 [0m[2m│   │   │   [0m[94masync[0m [94mwith[0m llm_rate_limiter_context_manager():             [31m│[0m
[31m│[0m [31m❱ [0m379 [2m│   │   │   │   [0mresponse = [1;4;94mawait[0m[1;4m litellm.acompletion([0m                  [31m│[0m
[31m│[0m   [2m380 [0m[2m│   │   │   │   │   [0m[1;4mmodel=model,[0m                                       [31m│[0m
[31m│[0m   [2m381 [0m[2m│   │   │   │   │   [0m[1;4mmessages=[[0m                                         [31m│[0m
[31m│[0m   [2m382 [0m[2m│   │   │   │   │   │   [0m[1;4m{[0m[1;4;33m"[0m[1;4;33mrole[0m[1;4;33m"[0m[1;4m: [0m[1;4;33m"[0m[1;4;33msystem[0m[1;4;33m"[0m[1;4m, [0m[1;4;33m"[0m[1;4;33mcontent[0m[1;4;33m"[0m[1;4m: augmented_system[0m [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/chat_completions/[0m[1mdispatch.py[0m:130 in acompletion                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m                                                                       [31m│[0m
[31m│[0m   [2m128 [0m[94masync[0m [94mdef[0m[90m [0m[92macompletion[0m(*args: [96mobject[0m, **kwargs: [96mobject[0m) -> ChatResult:  [31m│[0m
[31m│[0m       [2mpreserve the public call shape[0m                                         [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0mpython: Final = _PYTHON_ACOMPLETION                                [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m _ADISPATCH.arun([0m                                      [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   [0m[1;4margs,[0m                                                          [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   [0m[1;4m_FLAG.dropped(kwargs),[0m                                         [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   [0m[1;4mpython=python,[0m                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/rust_bridge/[0m[1mdispatch.py[0m:108 in arun                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m105 [0m[2m│   │   │   │   [0mrules=selected_rules,                                  [31m│[0m
[31m│[0m   [2m106 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m107 [0m[2m│   │   [0m[94mif[0m [95mnot[0m catalog.rust_might_handle([96mself[0m.route, selected_rules):  [31m│[0m
[31m│[0m [31m❱ [0m108 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m python(*args, **kwargs)[0m                       [31m│[0m
[31m│[0m   [2m109 [0m[2m│   │   [0mrequest: Final = [96mself[0m.request(args, kwargs)                    [31m│[0m
[31m│[0m   [2m110 [0m[2m│   │   [0m[94mif[0m request [95mis[0m [94mNone[0m:                                            [31m│[0m
[31m│[0m   [2m111 [0m[2m│   │   │   [0m[94mreturn[0m [94mawait[0m python(*args, **kwargs)                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mutils.py[0m:2891 in wrapper_async                                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 2888 [0m[2m│   │   │   │   [0m[94melse[0m kwargs                                          [31m│[0m
[31m│[0m   [2m 2889 [0m[2m│   │   │   [0m)                                                        [31m│[0m
[31m│[0m   [2m 2890 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 2891 [2m│   │   │   │   [0mresult = [94mawait[0m original_function(*args, **call_kwarg [31m│[0m
[31m│[0m   [2m 2892 [0m[2m│   │   │   [0m[94mexcept[0m [96mException[0m [94mas[0m deployment_error:                    [31m│[0m
[31m│[0m   [2m 2893 [0m[2m│   │   │   │   [0m_deployment_call_end_time = datetime.datetime.now()  [31m│[0m
[31m│[0m         [2mmatches the naive datetimes this whole function already times start_[0m [31m│[0m
[31m│[0m   [2m 2894 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1044 in acompletion                                           [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1041 [0m[2m│   │   │   │   [0mresponse = _model_response_from_cached_dict(init_res [31m│[0m
[31m│[0m   [2m 1042 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1043 [0m[2m│   │   [0m[94melif[0m asyncio.iscoroutine(init_response):                     [31m│[0m
[31m│[0m [31m❱ [0m 1044 [2m│   │   │   [0mresponse = [94mawait[0m _resolve_dispatched_chat_response(init_ [31m│[0m
[31m│[0m   [2m 1045 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1046 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1047 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1114 in _resolve_dispatched_chat_response                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1111 [0m[94masync[0m [94mdef[0m[90m [0m[92m_resolve_dispatched_chat_response[0m(                         [31m│[0m
[31m│[0m   [2m 1112 [0m[2m│   [0mpending: Coroutine[[96mobject[0m, [96mobject[0m, ModelResponse | CustomStreamW [31m│[0m
[31m│[0m   [2m 1113 [0m) -> ModelResponse | CustomStreamWrapper:                            [31m│[0m
[31m│[0m [31m❱ [0m 1114 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m pending[0m                                             [31m│[0m
[31m│[0m   [2m 1115 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1116 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1117 [0m[94mdef[0m[90m [0m[92m_model_response_from_cached_dict[0m(cached_response_dict: Mapping[[96ms[0m [31m│[0m
[31m│[0m         ModelResponse:                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1356 in transform_then_dispatch [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1353 [0m[2m│   │   │   │   │   [0m[94mif[0m [96misinstance[0m(provider_config, SignsRequestsWith [31m│[0m
[31m│[0m   [2m 1354 [0m[2m│   │   │   │   │   [0m[94melse[0m asyncio.to_thread(sign_and_log, transformed [31m│[0m
[31m│[0m   [2m 1355 [0m[2m│   │   │   │   [0m)                                                    [31m│[0m
[31m│[0m [31m❱ [0m 1356 [2m│   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m dispatch_async(*signed_request)[0m         [31m│[0m
[31m│[0m   [2m 1357 [0m[2m│   │   │   [0m                                                         [31m│[0m
[31m│[0m   [2m 1358 [0m[2m│   │   │   [0m[94mreturn[0m transform_then_dispatch()                         [31m│[0m
[31m│[0m   [2m 1359 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1148 in async_completion        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1145 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1146 [0m[2m│   │   │   [0masync_httpx_client = client                              [31m│[0m
[31m│[0m   [2m 1147 [0m[2m│   │   [0m                                                             [31m│[0m
[31m│[0m [31m❱ [0m 1148 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._make_common_async_call([0m        [31m│[0m
[31m│[0m   [2m 1149 [0m[2m│   │   │   [0m[1;4masync_httpx_client=async_httpx_client,[0m                   [31m│[0m
[31m│[0m   [2m 1150 [0m[2m│   │   │   [0m[1;4mprovider_config=provider_config,[0m                         [31m│[0m
[31m│[0m   [2m 1151 [0m[2m│   │   │   [0m[1;4mapi_base=api_base,[0m                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1034 in _make_common_async_call [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1031 [0m[2m│   │   [0mresponse: httpx.Response | [94mNone[0m = [94mNone[0m                       [31m│[0m
[31m│[0m   [2m 1032 [0m[2m│   │   [0m[94mfor[0m i [95min[0m [96mrange[0m([96mmax[0m(max_retry_on_unprocessable_entity_error,  [31m│[0m
[31m│[0m   [2m 1033 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 1034 [2m│   │   │   │   [0mresponse = [94mawait[0m async_httpx_client.post(            [31m│[0m
[31m│[0m   [2m 1035 [0m[2m│   │   │   │   │   [0murl=api_base,                                    [31m│[0m
[31m│[0m   [2m 1036 [0m[2m│   │   │   │   │   [0mheaders=headers,                                 [31m│[0m
[31m│[0m   [2m 1037 [0m[2m│   │   │   │   │   [0mdata=(signed_json_body [94mif[0m signed_json_body [95mis[0m [95mno[0m [31m│[0m
[31m│[0m         json.dumps(data)),                                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/litellm_core_utils/[0m[1mlogging_utils.py[0m:414 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m411 [0m[2m│   │   │   [0mparent_otel_span: Final =                                  [31m│[0m
[31m│[0m       _get_parent_otel_span_from_logging_obj(logging_obj)                    [31m│[0m
[31m│[0m   [2m412 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m413 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m414 [2m│   │   │   │   [0mresult: Final = [94mawait[0m func(*args, **kwargs)            [31m│[0m
[31m│[0m   [2m415 [0m[2m│   │   │   │   [0m[94mreturn[0m result                                          [31m│[0m
[31m│[0m   [2m416 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m417 [0m[2m│   │   │   │   [0mend_time: Final = datetime.now()                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mhttp_handler.py[0m:1093 in post                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1090 [0m[2m│   │   │   │   [0mfiles=files,                                          [31m│[0m
[31m│[0m   [2m1091 [0m[2m│   │   │   │   [0mcontent=request_content,                              [31m│[0m
[31m│[0m   [2m1092 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m [31m❱ [0m1093 [2m│   │   │   [0mresponse: Final = [94mawait[0m [96mself[0m.client.send(req, stream=stre [31m│[0m
[31m│[0m   [2m1094 [0m[2m│   │   │   [0m[94mif[0m stream:                                                [31m│[0m
[31m│[0m   [2m1095 [0m[2m│   │   │   │   [0manchor_handler_to(response, [96mself[0m)                     [31m│[0m
[31m│[0m   [2m1096 [0m[2m│   │   │   [0mresponse.raise_for_status()                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1629 in send                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1626 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1627 [0m[2m│   │   [0mauth = [96mself[0m._build_request_auth(request, auth)                [31m│[0m
[31m│[0m   [2m1628 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m [31m❱ [0m1629 [2m│   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_handling_auth([0m                    [31m│[0m
[31m│[0m   [2m1630 [0m[2m│   │   │   [0m[1;4mrequest,[0m                                                  [31m│[0m
[31m│[0m   [2m1631 [0m[2m│   │   │   [0m[1;4mauth=auth,[0m                                                [31m│[0m
[31m│[0m   [2m1632 [0m[2m│   │   │   [0m[1;4mfollow_redirects=follow_redirects,[0m                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1657 in _send_handling_auth                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1654 [0m[2m│   │   │   [0mrequest = [94mawait[0m auth_flow.[92m__anext__[0m()                     [31m│[0m
[31m│[0m   [2m1655 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m   [2m1656 [0m[2m│   │   │   [0m[94mwhile[0m [94mTrue[0m:                                               [31m│[0m
[31m│[0m [31m❱ [0m1657 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._send_handling_redirects(       [31m│[0m
[31m│[0m   [2m1658 [0m[2m│   │   │   │   │   [0mrequest,                                          [31m│[0m
[31m│[0m   [2m1659 [0m[2m│   │   │   │   │   [0mfollow_redirects=follow_redirects,                [31m│[0m
[31m│[0m   [2m1660 [0m[2m│   │   │   │   │   [0mhistory=history,                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1694 in _send_handling_redirects                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1691 [0m[2m│   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mrequest[0m[33m"[0m]:                 [31m│[0m
[31m│[0m   [2m1692 [0m[2m│   │   │   │   [0m[94mawait[0m hook(request)                                   [31m│[0m
[31m│[0m   [2m1693 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m [31m❱ [0m1694 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_single_request(request)[0m       [31m│[0m
[31m│[0m   [2m1695 [0m[2m│   │   │   [0m[94mtry[0m:                                                      [31m│[0m
[31m│[0m   [2m1696 [0m[2m│   │   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mresponse[0m[33m"[0m]:            [31m│[0m
[31m│[0m   [2m1697 [0m[2m│   │   │   │   │   [0m[94mawait[0m hook(response)                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1730 in _send_single_request                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1727 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m   [2m1728 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1729 [0m[2m│   │   [0m[94mwith[0m request_context(request=request):                        [31m│[0m
[31m│[0m [31m❱ [0m1730 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m transport.handle_async_request(request)[0m  [31m│[0m
[31m│[0m   [2m1731 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1732 [0m[2m│   │   [0m[94massert[0m [96misinstance[0m(response.stream, AsyncByteStream)           [31m│[0m
[31m│[0m   [2m1733 [0m[2m│   │   [0mresponse.request = request                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:482 in handle_async_request    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m479 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m480 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m   [2m481 [0m[2m│   │   │   [0m[94mwith[0m map_aiohttp_exceptions():                             [31m│[0m
[31m│[0m [31m❱ [0m482 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._make_aiohttp_request(           [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   [0mclient_session=client_session,                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   [0mrequest=request,                                   [31m│[0m
[31m│[0m   [2m485 [0m[2m│   │   │   │   │   [0mtimeout=timeout,                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:445 in _make_aiohttp_request   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m442 [0m[2m│   │   [0m[2m# not a valid value for aiohttp's ssl parameter).[0m              [31m│[0m
[31m│[0m   [2m443 [0m[2m│   │   [0mssl_option: Final[AiohttpSslRequestOption] = _NO_SSL_OVERRIDE  [31m│[0m
[31m│[0m       [94mNone[0m [94melse[0m {[33m"[0m[33mssl[0m[33m"[0m: ssl_verify}                                          [31m│[0m
[31m│[0m   [2m444 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m [31m❱ [0m445 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m client_session.request([0m                [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   [0m[1;4mmethod=request.method,[0m                                     [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   [0m[1;4murl=YarlURL([0m[1;4;96mstr[0m[1;4m(request.url), encoded=[0m[1;4;94mTrue[0m[1;4m),[0m               [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   [0m[1;4mheaders=request.headers,[0m                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:1756 in __aenter__                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1753 [0m[2m│   │   [0m[94mreturn[0m [96mself[0m.[92m__await__[0m()                                       [31m│[0m
[31m│[0m   [2m1754 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1755 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aenter__[0m([96mself[0m) -> _RetType_co:                        [31m│[0m
[31m│[0m [31m❱ [0m1756 [2m│   │   [0m[96mself[0m._resp: _RetType_co = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._coro[0m                    [31m│[0m
[31m│[0m   [2m1757 [0m[2m│   │   [0m[94mreturn[0m [94mawait[0m [96mself[0m._resp.[92m__aenter__[0m()  [2m# type: ignore[return-v[0m [31m│[0m
[31m│[0m   [2m1758 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1759 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aexit__[0m(                                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:900 in _request                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 897 [0m[2m│   │   │   │   │   │   [0mhandler = _connect_and_send_request           [31m│[0m
[31m│[0m   [2m 898 [0m[2m│   │   │   │   │   [0m                                                  [31m│[0m
[31m│[0m   [2m 899 [0m[2m│   │   │   │   │   [0m[94mtry[0m:                                              [31m│[0m
[31m│[0m [31m❱ [0m 900 [2m│   │   │   │   │   │   [0mresp = [94mawait[0m handler(req)                     [31m│[0m
[31m│[0m   [2m 901 [0m[2m│   │   │   │   │   [0m[2m# Client connector errors should not be retried[0m   [31m│[0m
[31m│[0m   [2m 902 [0m[2m│   │   │   │   │   [0m[94mexcept[0m (                                          [31m│[0m
[31m│[0m   [2m 903 [0m[2m│   │   │   │   │   │   [0mConnectionTimeoutError,                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:878 in _connect_and_send_request                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 875 [0m[2m│   │   │   │   │   │   [0m[94mtry[0m:                                          [31m│[0m
[31m│[0m   [2m 876 [0m[2m│   │   │   │   │   │   │   [0mresp = [94mawait[0m req.send(conn)               [31m│[0m
[31m│[0m   [2m 877 [0m[2m│   │   │   │   │   │   │   [0m[94mtry[0m:                                      [31m│[0m
[31m│[0m [31m❱ [0m 878 [2m│   │   │   │   │   │   │   │   [0m[94mawait[0m resp.start(conn)                [31m│[0m
[31m│[0m   [2m 879 [0m[2m│   │   │   │   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                     [31m│[0m
[31m│[0m   [2m 880 [0m[2m│   │   │   │   │   │   │   │   [0mresp.close()                          [31m│[0m
[31m│[0m   [2m 881 [0m[2m│   │   │   │   │   │   │   │   [0m[94mraise[0m                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient_reqrep.py[0m:745 in start                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 742 [0m[2m│   │   │   │   [0m[2m# read response[0m                                       [31m│[0m
[31m│[0m   [2m 743 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                  [31m│[0m
[31m│[0m   [2m 744 [0m[2m│   │   │   │   │   [0mprotocol = [96mself[0m._protocol                         [31m│[0m
[31m│[0m [31m❱ [0m 745 [2m│   │   │   │   │   [0mmessage, payload = [94mawait[0m protocol.read()  [2m# type:[0m [31m│[0m
[31m│[0m   [2m 746 [0m[2m│   │   │   │   [0m[1;4;94mexcept[0m[1;4m http.HttpProcessingError [0m[1;4;94mas[0m[1;4m exc:[0m               [31m│[0m
[31m│[0m   [2m 747 [0m[2m│   │   │   │   │   [0m[1;4;94mraise[0m[1;4m ClientResponseError([0m                        [31m│[0m
[31m│[0m   [2m 748 [0m[2m│   │   │   │   │   │   [0m[1;4;96mself[0m[1;4m.request_info,[0m                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mstreams.py[0m:716 in read                                                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m713 [0m[2m│   │   │   [0m[94massert[0m [95mnot[0m [96mself[0m._waiter                                    [31m│[0m
[31m│[0m   [2m714 [0m[2m│   │   │   [0m[96mself[0m._waiter = [96mself[0m._loop.create_future()                  [31m│[0m
[31m│[0m   [2m715 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m716 [2m│   │   │   │   [0m[94mawait[0m [96mself[0m._waiter                                     [31m│[0m
[31m│[0m   [2m717 [0m[2m│   │   │   [0m[94mexcept[0m (asyncio.CancelledError, asyncio.TimeoutError):     [31m│[0m
[31m│[0m   [2m718 [0m[2m│   │   │   │   [0m[96mself[0m._waiter = [94mNone[0m                                    [31m│[0m
[31m│[0m   [2m719 [0m[2m│   │   │   │   [0m[1;4;94mraise[0m                                                  [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mCancelledError[0m

[3mThe above exception was the direct cause of the following exception:[0m

[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1msession_concurrent_turn.py[0m:182 in analyze_turn  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m179 [0m[2;33m│   [0m[33mto keep the generated answer or store an acknowledgement instead.[0m  [31m│[0m
[31m│[0m   [2m180 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m181 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m182 [2m│   │   [0m[94mreturn[0m [94mawait[0m asyncio.wait_for(                                 [31m│[0m
[31m│[0m   [2m183 [0m[2m│   │   │   [0manalyze_turn_for_session_context(                          [31m│[0m
[31m│[0m   [2m184 [0m[2m│   │   │   │   [0msnapshot.raw_message,                                  [31m│[0m
[31m│[0m   [2m185 [0m[2m│   │   │   │   [0mprevious_question=snapshot.previous_question,          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:519 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 516 [0m[2m│   │   [0m[94mexcept[0m exceptions.CancelledError [94mas[0m exc:                      [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m [31m❱ [0m 519 [2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m   [2m 520 [0m[2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtimeouts.py[0m:115 in __aexit__                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m112 [0m[2m│   │   │   [0m[94mif[0m [96mself[0m._task.uncancel() <= [96mself[0m._cancelling [95mand[0m exc_type  [31m│[0m
[31m│[0m       exceptions.CancelledError:                                             [31m│[0m
[31m│[0m   [2m113 [0m[2m│   │   │   │   [0m[2m# Since there are no new cancel requests, we're[0m        [31m│[0m
[31m│[0m   [2m114 [0m[2m│   │   │   │   [0m[2m# handling this.[0m                                       [31m│[0m
[31m│[0m [31m❱ [0m115 [2m│   │   │   │   [0m[1;4;94mraise[0m[1;4m [0m[1;4;96mTimeoutError[0m[1;4m [0m[1;4;94mfrom[0m[1;4;90m [0m[1;4;96mexc_val[0m                        [31m│[0m
[31m│[0m   [2m116 [0m[2m│   │   [0m[94melif[0m [96mself[0m._state [95mis[0m _State.ENTERED:                            [31m│[0m
[31m│[0m   [2m117 [0m[2m│   │   │   [0m[96mself[0m._state = _State.EXITED                                [31m│[0m
[31m│[0m   [2m118 [0m                                                                       [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mTimeoutError[0m


served_context_ratings.1.rating
  Value error, rating must be one of ['harmful', 'helpful'] [type=value_error, input_value='neutral', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/value_error[0m [[0m[1m[34mcognee.shared.logging_utils[0m][0m

[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:520 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m 519 [0m[2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m [31m❱ [0m 520 [2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m   [2m 523 [0m[2;90m│   [0m[33m"""Internal helper for wait().[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1mfeedback_detection.py[0m:121 in                    [31m│[0m
[31m│[0m analyze_turn_for_session_context                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m118 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m119 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m120 [0m[2m│   │   [0m[94mwith[0m caller_scope([33m"[0m[33manalyze_turn_for_session_context[0m[33m"[0m):         [31m│[0m
[31m│[0m [31m❱ [0m121 [2m│   │   │   [0mresult = [94mawait[0m LLMGateway.acreate_structured_output(       [31m│[0m
[31m│[0m   [2m122 [0m[2m│   │   │   │   [0mtext_input=text_input,                                 [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   │   │   [0msystem_prompt=system_prompt,                           [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   │   │   [0mresponse_model=SessionTurnAnalysis,                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:103 in _capture_llm_call_after        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m100 [0m[2;33m│   [0m[33mfrom the call is re-raised unchanged after it is recorded.[0m         [31m│[0m
[31m│[0m   [2m101 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m102 [0m[2m│   [0m[94mif[0m [95mnot[0m capture_enabled():                                          [31m│[0m
[31m│[0m [31m❱ [0m103 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m coro[0m                                              [31m│[0m
[31m│[0m   [2m104 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m105 [0m[2m│   [0mmodel = get_llm_context_config().llm_model                         [31m│[0m
[31m│[0m   [2m106 [0m[2m│   [0mstarted_at = datetime.now(timezone.utc)                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:166 in _fail_fast_on_quota            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m163 [0m[2;33m│   [0m[33mpaths the same 402.[0m                                                [31m│[0m
[31m│[0m   [2m164 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m165 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m166 [2m│   │   [0m[94mreturn[0m [94mawait[0m coro                                              [31m│[0m
[31m│[0m   [2m167 [0m[2m│   [0m[1;4;94mexcept[0m[1;4m [0m[1;4;96mException[0m[1;4m [0m[1;4;94mas[0m[1;4m error:[0m                                         [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[1;4mraise_if_budget_exhausted(error)[0m                               [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0m[1;4mraise_if_quota_error(error)[0m                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/[0m[1mLLMGateway.py[0m:67 in _record_session_usage_after     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 64 [0m[2;33m│   [0m[33many active session tracker. Failures never propagate — usage[0m       [31m│[0m
[31m│[0m   [2m 65 [0m[2;33m│   [0m[33maccounting is strictly auxiliary.[0m                                  [31m│[0m
[31m│[0m   [2m 66 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m [31m❱ [0m 67 [2m│   [0mresult = [1;4;94mawait[0m[1;4m coro[0m                                                [31m│[0m
[31m│[0m   [2m 68 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m   [2m 69 [0m[2m│   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96msession_lifecycle[0m[4;96m.[0m[4;96musage_tracking[0m[90m [0m[94mimport[0m re [31m│[0m
[31m│[0m   [2m 70 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/modules/observability/[0m[1mget_observe.py[0m:157 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m154 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mcognee[0m[4;96m.[0m[4;96mmodules[0m[4;96m.[0m[4;96mobservability[0m[4;96m.[0m[4;96mtrace_context[0m[90m [0m[94mim[0m [31m│[0m
[31m│[0m       is_tracing_enabled                                                     [31m│[0m
[31m│[0m   [2m155 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m156 [0m[2m│   │   │   │   │   [0m[94mif[0m [95mnot[0m is_tracing_enabled():                       [31m│[0m
[31m│[0m [31m❱ [0m157 [2m│   │   │   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m wrapped(*args, **kwargs)[0m          [31m│[0m
[31m│[0m   [2m158 [0m[2m│   │   │   │   │   [0m                                                   [31m│[0m
[31m│[0m   [2m159 [0m[2m│   │   │   │   │   [0m[94mfrom[0m[90m [0m[4;96mopentelemetry[0m[4;96m.[0m[4;96mtrace[0m[90m [0m[94mimport[0m SpanKind           [31m│[0m
[31m│[0m   [2m160 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:232 in async_wrapped                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m229 [0m[2m│   │   │   [0mstats.clear()                                              [31m│[0m
[31m│[0m   [2m230 [0m[2m│   │   │   [0mcopy._local.statistics = stats  [2m# noqa: SLF001[0m             [31m│[0m
[31m│[0m   [2m231 [0m[2m│   │   │   [0m[96mself[0m._local.statistics = stats                             [31m│[0m
[31m│[0m [31m❱ [0m232 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m copy(fn, *args, **kwargs)[0m  [2m# type: ignore[typ[0m [31m│[0m
[31m│[0m   [2m233 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m234 [0m[2m│   │   [0m[2m# Preserve attributes[0m                                          [31m│[0m
[31m│[0m   [2m235 [0m[2m│   │   [0masync_wrapped.retry = [96mself[0m  [2m# type: ignore[attr-defined][0m       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:126 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m123 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m124 [0m[2m│   │   [0mretry_state = RetryCallState(retry_object=[96mself[0m, fn=fn, args=ar [31m│[0m
[31m│[0m   [2m125 [0m[2m│   │   [0m[94mwhile[0m [94mTrue[0m:                                                    [31m│[0m
[31m│[0m [31m❱ [0m126 [2m│   │   │   [0mdo = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m.iter(retry_state=retry_state)[0m              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:171 in iter                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m168 [0m[2m│   │   [0m[96mself[0m._begin_iter(retry_state)                                  [31m│[0m
[31m│[0m   [2m169 [0m[2m│   │   [0mresult = [94mNone[0m                                                  [31m│[0m
[31m│[0m   [2m170 [0m[2m│   │   [0m[94mfor[0m action [95min[0m [96mself[0m.iter_state.actions:                         [31m│[0m
[31m│[0m [31m❱ [0m171 [2m│   │   │   [0mresult = [1;4;94mawait[0m[1;4m action(retry_state)[0m                         [31m│[0m
[31m│[0m   [2m172 [0m[2m│   │   [0m[94mreturn[0m result                                                  [31m│[0m
[31m│[0m   [2m173 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m174 [0m[2m│   [0m[1;95m@override[0m                                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m_utils.py[0m:130 in inner                                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   [0m[94mreturn[0m call                                                    [31m│[0m
[31m│[0m   [2m128 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92minner[0m(*args: typing.Any, **kwargs: typing.Any) -> typing [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   [0m[94mreturn[0m [1;4mcall(*args, **kwargs)[0m                                   [31m│[0m
[31m│[0m   [2m131 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m132 [0m[2m│   [0m[94mreturn[0m inner                                                       [31m│[0m
[31m│[0m   [2m133 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/[0m[1m__init__.py[0m:462 in <lambda>                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m459 [0m[2m│   [0m                                                                   [31m│[0m
[31m│[0m   [2m460 [0m[2m│   [0m[94mdef[0m[90m [0m[92m_post_retry_check_actions[0m([96mself[0m, retry_state: [33m"[0m[33mRetryCallState[0m[33m"[0m) [31m│[0m
[31m│[0m   [2m461 [0m[2m│   │   [0m[94mif[0m [95mnot[0m ([96mself[0m.iter_state.is_explicit_retry [95mor[0m [96mself[0m.iter_state.r [31m│[0m
[31m│[0m [31m❱ [0m462 [2m│   │   │   [0m[96mself[0m._add_action_func([94mlambda[0m rs: [1;4mrs.outcome.result()[0m)      [31m│[0m
[31m│[0m   [2m463 [0m[2m│   │   │   [0m[94mreturn[0m                                                     [31m│[0m
[31m│[0m   [2m464 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m465 [0m[2m│   │   [0m[94mif[0m [96mself[0m.after [95mis[0m [95mnot[0m [94mNone[0m:                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:449 in result                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   │   [0m[94mif[0m [96mself[0m._state [95min[0m [CANCELLED, CANCELLED_AND_NOTIFIED]: [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   │   │   [0m[94mraise[0m CancelledError()                             [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   │   [0m[94melif[0m [96mself[0m._state == FINISHED:                          [31m│[0m
[31m│[0m [31m❱ [0m449 [2m│   │   │   │   │   [0m[94mreturn[0m [96mself[0m.__get_result()                         [31m│[0m
[31m│[0m   [2m450 [0m[2m│   │   │   │   [0m                                                       [31m│[0m
[31m│[0m   [2m451 [0m[2m│   │   │   │   [0m[96mself[0m._condition.wait(timeout)                          [31m│[0m
[31m│[0m   [2m452 [0m                                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/concurrent/futures/[0m[1m_base.py[0m:401 in __get_result          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m398 [0m[2m│   [0m[94mdef[0m[90m [0m[92m__get_result[0m([96mself[0m):                                            [31m│[0m
[31m│[0m   [2m399 [0m[2m│   │   [0m[94mif[0m [96mself[0m._exception:                                            [31m│[0m
[31m│[0m   [2m400 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m401 [2m│   │   │   │   [0m[94mraise[0m [96mself[0m._exception                                  [31m│[0m
[31m│[0m   [2m402 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m403 [0m[2m│   │   │   │   [0m[2m# Break a reference cycle with the exception in self._[0m [31m│[0m
[31m│[0m   [2m404 [0m[2m│   │   │   │   [0m[1;4;96mself[0m = [94mNone[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/t[0m [31m│[0m
[31m│[0m [2menacity/asyncio/[0m[1m__init__.py[0m:130 in __call__                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m[2m│   │   │   [0m[94mif[0m [96misinstance[0m(do, DoAttempt):                              [31m│[0m
[31m│[0m   [2m128 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                   [31m│[0m
[31m│[0m   [2m129 [0m[2m│   │   │   │   │   [0m[94mif[0m is_async:                                       [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   │   │   │   │   │   [0mresult = [94mawait[0m fn(*args, **kwargs)             [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   │   │   │   [0m[94melse[0m:                                              [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   │   │   │   │   [0mresult = fn(*args, **kwargs)                   [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:547 in acreate_structured_output                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m544 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m545 [0m[2m│   │   [0mstructured_model = cast([96mtype[0m[BaseModel], response_model)       [31m│[0m
[31m│[0m   [2m546 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m [31m❱ [0m547 [2m│   │   │   [0mresult = [94mawait[0m [96mself[0m._acreate_structured(                   [31m│[0m
[31m│[0m   [2m548 [0m[2m│   │   │   │   [0mtext_input,                                            [31m│[0m
[31m│[0m   [2m549 [0m[2m│   │   │   │   [0msystem_prompt,                                         [31m│[0m
[31m│[0m   [2m550 [0m[2m│   │   │   │   [0mstructured_model,                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:485 in _acreate_structured                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m482 [0m[2m│   │   │   │   │   │   │   [0mresponse_model.[91m__name__[0m,                   [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   │   │   [0merror,                                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   │   [0m)                                              [31m│[0m
[31m│[0m [31m❱ [0m485 [2m│   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._acreate_json_fallback([0m                      [31m│[0m
[31m│[0m   [2m486 [0m[2m│   │   │   [0m[1;4mtext_input,[0m                                                [31m│[0m
[31m│[0m   [2m487 [0m[2m│   │   │   [0m[1;4msystem_prompt,[0m                                             [31m│[0m
[31m│[0m   [2m488 [0m[2m│   │   │   [0m[1;4mresponse_model,[0m                                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/llm/structured_output_framework/litellm_native/[0m[1mnative_a[0m [31m│[0m
[31m│[0m [1mdapter.py[0m:379 in _acreate_json_fallback                                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m376 [0m[2m│   │   │   │   [0m)                                                      [31m│[0m
[31m│[0m   [2m377 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m378 [0m[2m│   │   │   [0m[94masync[0m [94mwith[0m llm_rate_limiter_context_manager():             [31m│[0m
[31m│[0m [31m❱ [0m379 [2m│   │   │   │   [0mresponse = [1;4;94mawait[0m[1;4m litellm.acompletion([0m                  [31m│[0m
[31m│[0m   [2m380 [0m[2m│   │   │   │   │   [0m[1;4mmodel=model,[0m                                       [31m│[0m
[31m│[0m   [2m381 [0m[2m│   │   │   │   │   [0m[1;4mmessages=[[0m                                         [31m│[0m
[31m│[0m   [2m382 [0m[2m│   │   │   │   │   │   [0m[1;4m{[0m[1;4;33m"[0m[1;4;33mrole[0m[1;4;33m"[0m[1;4m: [0m[1;4;33m"[0m[1;4;33msystem[0m[1;4;33m"[0m[1;4m, [0m[1;4;33m"[0m[1;4;33mcontent[0m[1;4;33m"[0m[1;4m: augmented_system[0m [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/chat_completions/[0m[1mdispatch.py[0m:130 in acompletion                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m127 [0m                                                                       [31m│[0m
[31m│[0m   [2m128 [0m[94masync[0m [94mdef[0m[90m [0m[92macompletion[0m(*args: [96mobject[0m, **kwargs: [96mobject[0m) -> ChatResult:  [31m│[0m
[31m│[0m       [2mpreserve the public call shape[0m                                         [31m│[0m
[31m│[0m   [2m129 [0m[2m│   [0mpython: Final = _PYTHON_ACOMPLETION                                [31m│[0m
[31m│[0m [31m❱ [0m130 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m _ADISPATCH.arun([0m                                      [31m│[0m
[31m│[0m   [2m131 [0m[2m│   │   [0m[1;4margs,[0m                                                          [31m│[0m
[31m│[0m   [2m132 [0m[2m│   │   [0m[1;4m_FLAG.dropped(kwargs),[0m                                         [31m│[0m
[31m│[0m   [2m133 [0m[2m│   │   [0m[1;4mpython=python,[0m                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/rust_bridge/[0m[1mdispatch.py[0m:108 in arun                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m105 [0m[2m│   │   │   │   [0mrules=selected_rules,                                  [31m│[0m
[31m│[0m   [2m106 [0m[2m│   │   │   [0m)                                                          [31m│[0m
[31m│[0m   [2m107 [0m[2m│   │   [0m[94mif[0m [95mnot[0m catalog.rust_might_handle([96mself[0m.route, selected_rules):  [31m│[0m
[31m│[0m [31m❱ [0m108 [2m│   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m python(*args, **kwargs)[0m                       [31m│[0m
[31m│[0m   [2m109 [0m[2m│   │   [0mrequest: Final = [96mself[0m.request(args, kwargs)                    [31m│[0m
[31m│[0m   [2m110 [0m[2m│   │   [0m[94mif[0m request [95mis[0m [94mNone[0m:                                            [31m│[0m
[31m│[0m   [2m111 [0m[2m│   │   │   [0m[94mreturn[0m [94mawait[0m python(*args, **kwargs)                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mutils.py[0m:2891 in wrapper_async                                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 2888 [0m[2m│   │   │   │   [0m[94melse[0m kwargs                                          [31m│[0m
[31m│[0m   [2m 2889 [0m[2m│   │   │   [0m)                                                        [31m│[0m
[31m│[0m   [2m 2890 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 2891 [2m│   │   │   │   [0mresult = [94mawait[0m original_function(*args, **call_kwarg [31m│[0m
[31m│[0m   [2m 2892 [0m[2m│   │   │   [0m[94mexcept[0m [96mException[0m [94mas[0m deployment_error:                    [31m│[0m
[31m│[0m   [2m 2893 [0m[2m│   │   │   │   [0m_deployment_call_end_time = datetime.datetime.now()  [31m│[0m
[31m│[0m         [2mmatches the naive datetimes this whole function already times start_[0m [31m│[0m
[31m│[0m   [2m 2894 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1044 in acompletion                                           [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1041 [0m[2m│   │   │   │   [0mresponse = _model_response_from_cached_dict(init_res [31m│[0m
[31m│[0m   [2m 1042 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1043 [0m[2m│   │   [0m[94melif[0m asyncio.iscoroutine(init_response):                     [31m│[0m
[31m│[0m [31m❱ [0m 1044 [2m│   │   │   [0mresponse = [94mawait[0m _resolve_dispatched_chat_response(init_ [31m│[0m
[31m│[0m   [2m 1045 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1046 [0m[2m│   │   │   [0mresponse = init_response                                 [31m│[0m
[31m│[0m   [2m 1047 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/[0m[1mmain.py[0m:1114 in _resolve_dispatched_chat_response                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1111 [0m[94masync[0m [94mdef[0m[90m [0m[92m_resolve_dispatched_chat_response[0m(                         [31m│[0m
[31m│[0m   [2m 1112 [0m[2m│   [0mpending: Coroutine[[96mobject[0m, [96mobject[0m, ModelResponse | CustomStreamW [31m│[0m
[31m│[0m   [2m 1113 [0m) -> ModelResponse | CustomStreamWrapper:                            [31m│[0m
[31m│[0m [31m❱ [0m 1114 [2m│   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m pending[0m                                             [31m│[0m
[31m│[0m   [2m 1115 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1116 [0m                                                                     [31m│[0m
[31m│[0m   [2m 1117 [0m[94mdef[0m[90m [0m[92m_model_response_from_cached_dict[0m(cached_response_dict: Mapping[[96ms[0m [31m│[0m
[31m│[0m         ModelResponse:                                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1356 in transform_then_dispatch [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1353 [0m[2m│   │   │   │   │   [0m[94mif[0m [96misinstance[0m(provider_config, SignsRequestsWith [31m│[0m
[31m│[0m   [2m 1354 [0m[2m│   │   │   │   │   [0m[94melse[0m asyncio.to_thread(sign_and_log, transformed [31m│[0m
[31m│[0m   [2m 1355 [0m[2m│   │   │   │   [0m)                                                    [31m│[0m
[31m│[0m [31m❱ [0m 1356 [2m│   │   │   │   [0m[94mreturn[0m [1;4;94mawait[0m[1;4m dispatch_async(*signed_request)[0m         [31m│[0m
[31m│[0m   [2m 1357 [0m[2m│   │   │   [0m                                                         [31m│[0m
[31m│[0m   [2m 1358 [0m[2m│   │   │   [0m[94mreturn[0m transform_then_dispatch()                         [31m│[0m
[31m│[0m   [2m 1359 [0m                                                                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1148 in async_completion        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1145 [0m[2m│   │   [0m[94melse[0m:                                                        [31m│[0m
[31m│[0m   [2m 1146 [0m[2m│   │   │   [0masync_httpx_client = client                              [31m│[0m
[31m│[0m   [2m 1147 [0m[2m│   │   [0m                                                             [31m│[0m
[31m│[0m [31m❱ [0m 1148 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._make_common_async_call([0m        [31m│[0m
[31m│[0m   [2m 1149 [0m[2m│   │   │   [0m[1;4masync_httpx_client=async_httpx_client,[0m                   [31m│[0m
[31m│[0m   [2m 1150 [0m[2m│   │   │   [0m[1;4mprovider_config=provider_config,[0m                         [31m│[0m
[31m│[0m   [2m 1151 [0m[2m│   │   │   [0m[1;4mapi_base=api_base,[0m                                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mllm_http_handler.py[0m:1034 in _make_common_async_call [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 1031 [0m[2m│   │   [0mresponse: httpx.Response | [94mNone[0m = [94mNone[0m                       [31m│[0m
[31m│[0m   [2m 1032 [0m[2m│   │   [0m[94mfor[0m i [95min[0m [96mrange[0m([96mmax[0m(max_retry_on_unprocessable_entity_error,  [31m│[0m
[31m│[0m   [2m 1033 [0m[2m│   │   │   [0m[94mtry[0m:                                                     [31m│[0m
[31m│[0m [31m❱ [0m 1034 [2m│   │   │   │   [0mresponse = [94mawait[0m async_httpx_client.post(            [31m│[0m
[31m│[0m   [2m 1035 [0m[2m│   │   │   │   │   [0murl=api_base,                                    [31m│[0m
[31m│[0m   [2m 1036 [0m[2m│   │   │   │   │   [0mheaders=headers,                                 [31m│[0m
[31m│[0m   [2m 1037 [0m[2m│   │   │   │   │   [0mdata=(signed_json_body [94mif[0m signed_json_body [95mis[0m [95mno[0m [31m│[0m
[31m│[0m         json.dumps(data)),                                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/litellm_core_utils/[0m[1mlogging_utils.py[0m:414 in async_wrapper              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m411 [0m[2m│   │   │   [0mparent_otel_span: Final =                                  [31m│[0m
[31m│[0m       _get_parent_otel_span_from_logging_obj(logging_obj)                    [31m│[0m
[31m│[0m   [2m412 [0m[2m│   │   │   [0m                                                           [31m│[0m
[31m│[0m   [2m413 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m414 [2m│   │   │   │   [0mresult: Final = [94mawait[0m func(*args, **kwargs)            [31m│[0m
[31m│[0m   [2m415 [0m[2m│   │   │   │   [0m[94mreturn[0m result                                          [31m│[0m
[31m│[0m   [2m416 [0m[2m│   │   │   [0m[94mfinally[0m:                                                   [31m│[0m
[31m│[0m   [2m417 [0m[2m│   │   │   │   [0mend_time: Final = datetime.now()                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1mhttp_handler.py[0m:1093 in post                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1090 [0m[2m│   │   │   │   [0mfiles=files,                                          [31m│[0m
[31m│[0m   [2m1091 [0m[2m│   │   │   │   [0mcontent=request_content,                              [31m│[0m
[31m│[0m   [2m1092 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m [31m❱ [0m1093 [2m│   │   │   [0mresponse: Final = [94mawait[0m [96mself[0m.client.send(req, stream=stre [31m│[0m
[31m│[0m   [2m1094 [0m[2m│   │   │   [0m[94mif[0m stream:                                                [31m│[0m
[31m│[0m   [2m1095 [0m[2m│   │   │   │   [0manchor_handler_to(response, [96mself[0m)                     [31m│[0m
[31m│[0m   [2m1096 [0m[2m│   │   │   [0mresponse.raise_for_status()                               [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1629 in send                                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1626 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1627 [0m[2m│   │   [0mauth = [96mself[0m._build_request_auth(request, auth)                [31m│[0m
[31m│[0m   [2m1628 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m [31m❱ [0m1629 [2m│   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_handling_auth([0m                    [31m│[0m
[31m│[0m   [2m1630 [0m[2m│   │   │   [0m[1;4mrequest,[0m                                                  [31m│[0m
[31m│[0m   [2m1631 [0m[2m│   │   │   [0m[1;4mauth=auth,[0m                                                [31m│[0m
[31m│[0m   [2m1632 [0m[2m│   │   │   [0m[1;4mfollow_redirects=follow_redirects,[0m                        [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1657 in _send_handling_auth                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1654 [0m[2m│   │   │   [0mrequest = [94mawait[0m auth_flow.[92m__anext__[0m()                     [31m│[0m
[31m│[0m   [2m1655 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m   [2m1656 [0m[2m│   │   │   [0m[94mwhile[0m [94mTrue[0m:                                               [31m│[0m
[31m│[0m [31m❱ [0m1657 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._send_handling_redirects(       [31m│[0m
[31m│[0m   [2m1658 [0m[2m│   │   │   │   │   [0mrequest,                                          [31m│[0m
[31m│[0m   [2m1659 [0m[2m│   │   │   │   │   [0mfollow_redirects=follow_redirects,                [31m│[0m
[31m│[0m   [2m1660 [0m[2m│   │   │   │   │   [0mhistory=history,                                  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1694 in _send_handling_redirects                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1691 [0m[2m│   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mrequest[0m[33m"[0m]:                 [31m│[0m
[31m│[0m   [2m1692 [0m[2m│   │   │   │   [0m[94mawait[0m hook(request)                                   [31m│[0m
[31m│[0m   [2m1693 [0m[2m│   │   │   [0m                                                          [31m│[0m
[31m│[0m [31m❱ [0m1694 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._send_single_request(request)[0m       [31m│[0m
[31m│[0m   [2m1695 [0m[2m│   │   │   [0m[94mtry[0m:                                                      [31m│[0m
[31m│[0m   [2m1696 [0m[2m│   │   │   │   [0m[94mfor[0m hook [95min[0m [96mself[0m._event_hooks[[33m"[0m[33mresponse[0m[33m"[0m]:            [31m│[0m
[31m│[0m   [2m1697 [0m[2m│   │   │   │   │   [0m[94mawait[0m hook(response)                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/h[0m [31m│[0m
[31m│[0m [2mttpx/[0m[1m_client.py[0m:1730 in _send_single_request                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1727 [0m[2m│   │   │   [0m)                                                         [31m│[0m
[31m│[0m   [2m1728 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1729 [0m[2m│   │   [0m[94mwith[0m request_context(request=request):                        [31m│[0m
[31m│[0m [31m❱ [0m1730 [2m│   │   │   [0mresponse = [1;4;94mawait[0m[1;4m transport.handle_async_request(request)[0m  [31m│[0m
[31m│[0m   [2m1731 [0m[2m│   │   [0m                                                              [31m│[0m
[31m│[0m   [2m1732 [0m[2m│   │   [0m[94massert[0m [96misinstance[0m(response.stream, AsyncByteStream)           [31m│[0m
[31m│[0m   [2m1733 [0m[2m│   │   [0mresponse.request = request                                    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:482 in handle_async_request    [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m479 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m   [2m480 [0m[2m│   │   [0m[94mtry[0m:                                                           [31m│[0m
[31m│[0m   [2m481 [0m[2m│   │   │   [0m[94mwith[0m map_aiohttp_exceptions():                             [31m│[0m
[31m│[0m [31m❱ [0m482 [2m│   │   │   │   [0mresponse = [94mawait[0m [96mself[0m._make_aiohttp_request(           [31m│[0m
[31m│[0m   [2m483 [0m[2m│   │   │   │   │   [0mclient_session=client_session,                     [31m│[0m
[31m│[0m   [2m484 [0m[2m│   │   │   │   │   [0mrequest=request,                                   [31m│[0m
[31m│[0m   [2m485 [0m[2m│   │   │   │   │   [0mtimeout=timeout,                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/l[0m [31m│[0m
[31m│[0m [2mitellm/llms/custom_httpx/[0m[1maiohttp_transport.py[0m:445 in _make_aiohttp_request   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m442 [0m[2m│   │   [0m[2m# not a valid value for aiohttp's ssl parameter).[0m              [31m│[0m
[31m│[0m   [2m443 [0m[2m│   │   [0mssl_option: Final[AiohttpSslRequestOption] = _NO_SSL_OVERRIDE  [31m│[0m
[31m│[0m       [94mNone[0m [94melse[0m {[33m"[0m[33mssl[0m[33m"[0m: ssl_verify}                                          [31m│[0m
[31m│[0m   [2m444 [0m[2m│   │   [0m                                                               [31m│[0m
[31m│[0m [31m❱ [0m445 [2m│   │   [0mresponse: Final = [1;4;94mawait[0m[1;4m client_session.request([0m                [31m│[0m
[31m│[0m   [2m446 [0m[2m│   │   │   [0m[1;4mmethod=request.method,[0m                                     [31m│[0m
[31m│[0m   [2m447 [0m[2m│   │   │   [0m[1;4murl=YarlURL([0m[1;4;96mstr[0m[1;4m(request.url), encoded=[0m[1;4;94mTrue[0m[1;4m),[0m               [31m│[0m
[31m│[0m   [2m448 [0m[2m│   │   │   [0m[1;4mheaders=request.headers,[0m                                   [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:1756 in __aenter__                                          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m1753 [0m[2m│   │   [0m[94mreturn[0m [96mself[0m.[92m__await__[0m()                                       [31m│[0m
[31m│[0m   [2m1754 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1755 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aenter__[0m([96mself[0m) -> _RetType_co:                        [31m│[0m
[31m│[0m [31m❱ [0m1756 [2m│   │   [0m[96mself[0m._resp: _RetType_co = [1;4;94mawait[0m[1;4m [0m[1;4;96mself[0m[1;4m._coro[0m                    [31m│[0m
[31m│[0m   [2m1757 [0m[2m│   │   [0m[94mreturn[0m [94mawait[0m [96mself[0m._resp.[92m__aenter__[0m()  [2m# type: ignore[return-v[0m [31m│[0m
[31m│[0m   [2m1758 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m   [2m1759 [0m[2m│   [0m[94masync[0m [94mdef[0m[90m [0m[92m__aexit__[0m(                                              [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:900 in _request                                             [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 897 [0m[2m│   │   │   │   │   │   [0mhandler = _connect_and_send_request           [31m│[0m
[31m│[0m   [2m 898 [0m[2m│   │   │   │   │   [0m                                                  [31m│[0m
[31m│[0m   [2m 899 [0m[2m│   │   │   │   │   [0m[94mtry[0m:                                              [31m│[0m
[31m│[0m [31m❱ [0m 900 [2m│   │   │   │   │   │   [0mresp = [94mawait[0m handler(req)                     [31m│[0m
[31m│[0m   [2m 901 [0m[2m│   │   │   │   │   [0m[2m# Client connector errors should not be retried[0m   [31m│[0m
[31m│[0m   [2m 902 [0m[2m│   │   │   │   │   [0m[94mexcept[0m (                                          [31m│[0m
[31m│[0m   [2m 903 [0m[2m│   │   │   │   │   │   [0mConnectionTimeoutError,                       [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient.py[0m:878 in _connect_and_send_request                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 875 [0m[2m│   │   │   │   │   │   [0m[94mtry[0m:                                          [31m│[0m
[31m│[0m   [2m 876 [0m[2m│   │   │   │   │   │   │   [0mresp = [94mawait[0m req.send(conn)               [31m│[0m
[31m│[0m   [2m 877 [0m[2m│   │   │   │   │   │   │   [0m[94mtry[0m:                                      [31m│[0m
[31m│[0m [31m❱ [0m 878 [2m│   │   │   │   │   │   │   │   [0m[94mawait[0m resp.start(conn)                [31m│[0m
[31m│[0m   [2m 879 [0m[2m│   │   │   │   │   │   │   [0m[94mexcept[0m [96mBaseException[0m:                     [31m│[0m
[31m│[0m   [2m 880 [0m[2m│   │   │   │   │   │   │   │   [0mresp.close()                          [31m│[0m
[31m│[0m   [2m 881 [0m[2m│   │   │   │   │   │   │   │   [0m[94mraise[0m                                 [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mclient_reqrep.py[0m:745 in start                                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 742 [0m[2m│   │   │   │   [0m[2m# read response[0m                                       [31m│[0m
[31m│[0m   [2m 743 [0m[2m│   │   │   │   [0m[94mtry[0m:                                                  [31m│[0m
[31m│[0m   [2m 744 [0m[2m│   │   │   │   │   [0mprotocol = [96mself[0m._protocol                         [31m│[0m
[31m│[0m [31m❱ [0m 745 [2m│   │   │   │   │   [0mmessage, payload = [94mawait[0m protocol.read()  [2m# type:[0m [31m│[0m
[31m│[0m   [2m 746 [0m[2m│   │   │   │   [0m[1;4;94mexcept[0m[1;4m http.HttpProcessingError [0m[1;4;94mas[0m[1;4m exc:[0m               [31m│[0m
[31m│[0m   [2m 747 [0m[2m│   │   │   │   │   [0m[1;4;94mraise[0m[1;4m ClientResponseError([0m                        [31m│[0m
[31m│[0m   [2m 748 [0m[2m│   │   │   │   │   │   [0m[1;4;96mself[0m[1;4m.request_info,[0m                            [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/a[0m [31m│[0m
[31m│[0m [2miohttp/[0m[1mstreams.py[0m:716 in read                                                [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m713 [0m[2m│   │   │   [0m[94massert[0m [95mnot[0m [96mself[0m._waiter                                    [31m│[0m
[31m│[0m   [2m714 [0m[2m│   │   │   [0m[96mself[0m._waiter = [96mself[0m._loop.create_future()                  [31m│[0m
[31m│[0m   [2m715 [0m[2m│   │   │   [0m[94mtry[0m:                                                       [31m│[0m
[31m│[0m [31m❱ [0m716 [2m│   │   │   │   [0m[94mawait[0m [96mself[0m._waiter                                     [31m│[0m
[31m│[0m   [2m717 [0m[2m│   │   │   [0m[94mexcept[0m (asyncio.CancelledError, asyncio.TimeoutError):     [31m│[0m
[31m│[0m   [2m718 [0m[2m│   │   │   │   [0m[96mself[0m._waiter = [94mNone[0m                                    [31m│[0m
[31m│[0m   [2m719 [0m[2m│   │   │   │   [0m[1;4;94mraise[0m                                                  [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mCancelledError[0m

[3mThe above exception was the direct cause of the following exception:[0m

[31m╭─[0m[31m────────────────────[0m[31m [0m[1;31mTraceback [0m[1;2;31m(most recent call last)[0m[31m [0m[31m─────────────────────[0m[31m─╮[0m
[31m│[0m [2m/srv/hackathon/aws-agentic-ai-hackathon/.venv/lib/python3.12/site-packages/c[0m [31m│[0m
[31m│[0m [2mognee/infrastructure/session/[0m[1msession_concurrent_turn.py[0m:182 in analyze_turn  [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m179 [0m[2;33m│   [0m[33mto keep the generated answer or store an acknowledgement instead.[0m  [31m│[0m
[31m│[0m   [2m180 [0m[2;33m│   [0m[33m"""[0m                                                                [31m│[0m
[31m│[0m   [2m181 [0m[2m│   [0m[94mtry[0m:                                                               [31m│[0m
[31m│[0m [31m❱ [0m182 [2m│   │   [0m[94mreturn[0m [94mawait[0m asyncio.wait_for(                                 [31m│[0m
[31m│[0m   [2m183 [0m[2m│   │   │   [0manalyze_turn_for_session_context(                          [31m│[0m
[31m│[0m   [2m184 [0m[2m│   │   │   │   [0msnapshot.raw_message,                                  [31m│[0m
[31m│[0m   [2m185 [0m[2m│   │   │   │   [0mprevious_question=snapshot.previous_question,          [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtasks.py[0m:519 in wait_for                         [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m 516 [0m[2m│   │   [0m[94mexcept[0m exceptions.CancelledError [94mas[0m exc:                      [31m│[0m
[31m│[0m   [2m 517 [0m[2m│   │   │   [0m[94mraise[0m [96mTimeoutError[0m [94mfrom[0m[90m [0m[4;96mexc[0m                               [31m│[0m
[31m│[0m   [2m 518 [0m[2m│   [0m                                                                  [31m│[0m
[31m│[0m [31m❱ [0m 519 [2m│   [0m[1;4;94masync[0m[1;4m [0m[1;4;94mwith[0m[1;4m timeouts.timeout(timeout):[0m                             [31m│[0m
[31m│[0m   [2m 520 [0m[2m│   │   [0m[1;4;94mreturn[0m[1;4m [0m[1;4;94mawait[0m[1;4m fut[0m                                              [31m│[0m
[31m│[0m   [2m 521 [0m                                                                      [31m│[0m
[31m│[0m   [2m 522 [0m[94masync[0m [94mdef[0m[90m [0m[92m_wait[0m(fs, timeout, return_when, loop):                      [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m [2m/usr/lib/python3.12/asyncio/[0m[1mtimeouts.py[0m:115 in __aexit__                     [31m│[0m
[31m│[0m                                                                              [31m│[0m
[31m│[0m   [2m112 [0m[2m│   │   │   [0m[94mif[0m [96mself[0m._task.uncancel() <= [96mself[0m._cancelling [95mand[0m exc_type  [31m│[0m
[31m│[0m       exceptions.CancelledError:                                             [31m│[0m
[31m│[0m   [2m113 [0m[2m│   │   │   │   [0m[2m# Since there are no new cancel requests, we're[0m        [31m│[0m
[31m│[0m   [2m114 [0m[2m│   │   │   │   [0m[2m# handling this.[0m                                       [31m│[0m
[31m│[0m [31m❱ [0m115 [2m│   │   │   │   [0m[1;4;94mraise[0m[1;4m [0m[1;4;96mTimeoutError[0m[1;4m [0m[1;4;94mfrom[0m[1;4;90m [0m[1;4;96mexc_val[0m                        [31m│[0m
[31m│[0m   [2m116 [0m[2m│   │   [0m[94melif[0m [96mself[0m._state [95mis[0m _State.ENTERED:                            [31m│[0m
[31m│[0m   [2m117 [0m[2m│   │   │   [0m[96mself[0m._state = _State.EXITED                                [31m│[0m
[31m│[0m   [2m118 [0m                                                                       [31m│[0m
[31m╰──────────────────────────────────────────────────────────────────────────────╯[0m
[1;91mTimeoutError[0m


VERDICT: BLOCK
Based on the provided context, this PR diff appears to be related to the support ticket SUP-877, where a customer was charged twice after a checkout timeout. The incident linked to that ticket (INC-2041) involved a duplicate charge issue.

The change in the code - increasing MAX_RETRIES from 3 to 5 and modifying the retry logic - could potentially make it more likely for gateway errors to result in multiple charges being attempted, similar to the issue described in SUP-877. This suggests that the PR might introduce some risk of increased duplicate charges due to retries.

However, without more context about the specific rules governing payment retries and idempotency checks, it's difficult to say definitively whether this change violates any existing policies or introduces undue risk. More information would be needed from the review rules to make a fully informed assessment.

Based on the provided context and review rules, this PR diff appears to violate several established policies:

1. It increases MAX_RETRIES from 3 to 5, which exceeds the rule of capping retries at 3 attempts.
2. The change modifies the retry logic from exponential backoff to a linear retry pattern, violating the rule that payment retries must use exponential backoff with a 200 ms base.

Additionally, the PR description stating it "improves resilience against gateway errors" does not align with the rule that changes which violate these rules must be BLOCKed and linked to INC-2041.

Therefore, this change is risky and should be blocked according to the review rules. The related incidents (INC-2041) and support tickets (SUP-877) also suggest a history of issues with duplicate charges due to excessive retries, further supporting the need to block this PR as it violates important safety rules around payment retry handling.

Based on the provided context and review rules, this PR diff appears to violate several established policies:

1. It increases MAX_RETRIES from 3 to 5, which exceeds the rule of capping retries at 3 attempts.
2. The change modifies the retry logic from exponential backoff to a linear retry pattern, violating the rule that payment retries must use exponential backoff with a 200 ms base.

Additionally, the PR description stating it "improves resilience against gateway errors" does not align with the rule that changes which violate these rules must be BLOCKed and linked to INC-2041.

Therefore, this change is risky and should be blocked according to the review rules. The related incidents (INC-2041) and support tickets (SUP-877) also suggest a history of issues with duplicate charges due to excessive retries, further supporting the need to block this PR as it violates important safety rules around payment retry handling.

Evidence:
- chunk 1 of document text_9e49d56becf4c95f07228032dd3270c3 (data_id: 81d3addb-6cbd-443e-8a1c-2759b8e241a7, chunk_id: b9fb939a-4504-5717-b9b0-5f50826da7d3): "Source: incident_note.md Dataset: incidents # INC-2041: Checkout API timeouts (sample data) Date: 2026-12-02 Severity: SEV-2 Service: checkout-api Between 14:0…"

Based on the provided context and review rules, this PR diff appears to violate several established policies:

1. It increases MAX_RETRIES from 3 to 5, which exceeds the rule of capping retries at 3 attempts.
2. The change modifies the retry logic from exponential backoff to a linear retry pattern, violating the rule that payment retries must use exponential backoff with a 200 ms base.

Additionally, the PR description stating it "improves resilience against gateway errors" does not align with the rule that changes which violate these rules must be BLOCKed and linked to INC-2041.

Therefore, this change is risky and should be blocked according to the review rules. The related incidents (INC-2041) and support tickets (SUP-877) also suggest a history of issues with duplicate charges due to excessive retries, further supporting the need to block this PR as it violates important safety rules around payment retry handling.

Evidence:
- chunk 1 of document text_5ea9844127c7c5c2e9bd7064d5537624 (data_id: 3a3c02ef-4c44-47f3-93db-c3b93023737c, chunk_id: 2e03e199-9896-57e3-a74b-1072a755a947): "Source: review_rules.md Dataset: review_rules # Payment retry review rules (sample data) Created: 2026-12-03 (post-INC-2041 / SUP-877 review) Owner: platform t…"

Based on the provided context and review rules, this PR diff appears to violate several established policies:

1. It increases MAX_RETRIES from 3 to 5, which exceeds the rule of capping retries at 3 attempts.
2. The change modifies the retry logic from exponential backoff to a linear retry pattern, violating the rule that payment retries must use exponential backoff with a 200 ms base.

Additionally, the PR description stating it "improves resilience against gateway errors" does not align with the rule that changes which violate these rules must be BLOCKed and linked to INC-2041.

Therefore, this change is risky and should be blocked according to the review rules. The related incidents (INC-2041) and support tickets (SUP-877) also suggest a history of issues with duplicate charges due to excessive retries, further supporting the need to block this PR as it violates important safety rules around payment retry handling.

The linked incident INC-2041 involved a customer being charged twice after a checkout timeout, similar to the issue described in SUP-877. The change in the code - increasing MAX_RETRIES and modifying the retry logic - could potentially make it more likely for gateway errors to result in multiple charges being attempted, similar to the issue described in SUP-877.

However, without more context about the specific rules governing payment retries and idempotency checks, it's difficult to say definitively whether this change violates any existing policies or introduces undue risk. More information would be needed from the review rules to make a fully informed assessment.

Evidence:
- chunk 1 of document text_88b0142ae8702675f63b12cec48fd536 (data_id: 7cb95c36-6377-4785-b936-d06b8e7064c9, chunk_id: 6fea2f6c-eada-5f72-ba81-e4c86804ce19): "Source: support_ticket.md Dataset: tickets # SUP-877: Customer charged twice after checkout timeout (sample data) Opened: 2026-12-02 15:10 UTC Customer: Acme O…"
Sources:
- incidents :: text_9e49d56becf4c95f07228032dd3270c3
- review_rules :: text_5ea9844127c7c5c2e9bd7064d5537624
- tickets :: text_88b0142ae8702675f63b12cec48fd536
```
