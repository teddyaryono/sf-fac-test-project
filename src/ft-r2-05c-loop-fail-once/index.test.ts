import { test } from "node:test";
import assert from "node:assert/strict";
import * as mod from "./index.ts";

test("runs", () => assert.equal(mod.run(), true));
test("guards null", () => assert.equal((mod as Record<string, any>).guard?.(null), false));
