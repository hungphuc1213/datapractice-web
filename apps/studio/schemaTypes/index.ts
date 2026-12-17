// apps/studio/schemaTypes/index.ts
import { course } from "./course";
import { choiceQuestion, orderQuestion, quiz, quizOption } from "./quiz";
import { topicContent } from "./topicContent";
import { faqItem, uiSection, uiString } from "./uiPage";

export const schemaTypes = [topicContent, quiz, quizOption, choiceQuestion, orderQuestion, course, uiSection, uiString, faqItem];

/** Loại document mà Studio không cho tạo mới / xóa / nhân bản (mọi document do script migrate tạo, ID cố định). */
export const LOCKED_TYPES = new Set(["topicContent", "quiz", "course", "uiSection"]);
